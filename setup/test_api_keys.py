"""Test that API keys work with a minimal live call."""
import os
from pathlib import Path

def load_env():
    env_file = Path(".env")
    if env_file.exists():
        from dotenv import load_dotenv
        load_dotenv()

def test_openai():
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Reply with just: OK"}],
        max_tokens=5,
    )
    result = response.choices[0].message.content.strip()
    assert "OK" in result, f"Unexpected response: {result}"
    print(" OK  OpenAI API")

def test_anthropic():
    import anthropic
    key = os.getenv("ANTHROPIC_API_KEY")
    if not key:
        print(" --  Anthropic API key not set, skipping")
        return
    client = anthropic.Anthropic(api_key=key)
    msg = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=5,
        messages=[{"role": "user", "content": "Reply with just: OK"}],
    )
    print(" OK  Anthropic API")

if __name__ == "__main__":
    load_env()
    print("\n=== API Key Tests ===\n")
    try:
        test_openai()
    except Exception as e:
        print(f"FAIL OpenAI: {e}")
    try:
        test_anthropic()
    except Exception as e:
        print(f"FAIL Anthropic: {e}")
    print("\nDone.")
