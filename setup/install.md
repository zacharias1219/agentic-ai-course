# Installation Guide

## Requirements

- Python 3.11 or 3.12
- pip 23+
- Git

## macOS

```bash
brew install python@3.11
python3.11 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Windows (PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```

## Linux (Ubuntu/Debian)

```bash
sudo apt update && sudo apt install python3.11 python3.11-venv python3-pip
python3.11 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Corporate Proxy

If you are behind a corporate proxy:

```bash
pip install --proxy http://proxy.company.com:8080 -r requirements.txt
```

Or set environment variables:

```bash
export HTTP_PROXY=http://proxy.company.com:8080
export HTTPS_PROXY=http://proxy.company.com:8080
```

## API Keys

Minimum required to start:
- `OPENAI_API_KEY` — Sessions 1–11
- Optional: `ANTHROPIC_API_KEY` for framework comparisons
- Optional: `LANGSMITH_API_KEY` for Session 8 observability

## Troubleshooting

See `../docs/troubleshooting.md`.
