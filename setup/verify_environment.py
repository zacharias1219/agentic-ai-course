"""Verify all dependencies and environment variables are correctly configured."""
import sys
import importlib
import os
from pathlib import Path

REQUIRED_PYTHON = (3, 11)
REQUIRED_PACKAGES = [
    "openai", "pydantic", "langgraph", "chromadb",
    "tiktoken", "opentelemetry.api", "langsmith",
    "httpx", "dotenv", "requests", "rich", "pytest",
]
REQUIRED_ENV = ["OPENAI_API_KEY"]
OPTIONAL_ENV = [
    "ANTHROPIC_API_KEY", "LANGSMITH_API_KEY", "LANGFUSE_SECRET_KEY",
    "HELICONE_API_KEY", "DATABASE_URL",
]

def check_python():
    if sys.version_info < REQUIRED_PYTHON:
        print(f"FAIL Python {REQUIRED_PYTHON[0]}.{REQUIRED_PYTHON[1]}+ required, got {sys.version}")
        return False
    print(f" OK  Python {sys.version.split()[0]}")
    return True

def check_packages():
    ok = True
    for pkg in REQUIRED_PACKAGES:
        mod = pkg.replace("-", "_").split(".")[0]
        try:
            importlib.import_module(mod)
            print(f" OK  {pkg}")
        except ImportError:
            print(f"FAIL {pkg} not installed")
            ok = False
    return ok

def check_env():
    env_file = Path(".env")
    if env_file.exists():
        from dotenv import load_dotenv
        load_dotenv()

    ok = True
    for var in REQUIRED_ENV:
        val = os.getenv(var)
        if not val or val == "":
            print(f"FAIL {var} is not set")
            ok = False
        else:
            masked = val[:6] + "..." + val[-4:] if len(val) > 10 else "***"
            print(f" OK  {var} = {masked}")

    for var in OPTIONAL_ENV:
        val = os.getenv(var)
        if not val:
            print(f" --  {var} not set (optional)")
        else:
            print(f" OK  {var} set")
    return ok

if __name__ == "__main__":
    print("\n=== Agentic AI Course — Environment Check ===\n")
    results = [
        check_python(),
        check_packages(),
        check_env(),
    ]
    print()
    if all(results):
        print("All checks passed. You are ready to start.")
    else:
        print("Some checks failed. See setup/install.md for help.")
        sys.exit(1)
