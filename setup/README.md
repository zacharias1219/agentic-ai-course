# Setup

Get your environment ready in 5 steps.

## Quick Start

```bash
# 1. Clone
git clone https://github.com/zacharias1219/agentic-ai-course.git
cd agentic-ai-course

# 2. Virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3. Dependencies
pip install -r requirements.txt

# 4. Environment variables
cp .env.example .env
# Edit .env with your API keys

# 5. Verify
python setup/verify_environment.py
```

For detailed platform-specific instructions see `install.md`.
