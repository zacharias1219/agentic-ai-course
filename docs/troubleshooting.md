# Troubleshooting

## Installation Issues

### `pip install` fails with SSL errors
```bash
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

### Corporate proxy blocks package downloads
```bash
pip install --proxy http://proxy.company.com:8080 -r requirements.txt
```
or set `HTTP_PROXY` / `HTTPS_PROXY` environment variables.

### Wrong Python version
```bash
python --version  # Must be 3.11+
which python      # Make sure venv is activated
```

## API Issues

### `AuthenticationError` from OpenAI
- Check that `.env` exists and `OPENAI_API_KEY` is set
- Make sure the key starts with `sk-`
- Run `python setup/test_api_keys.py`

### Rate limit errors during exercises
- Use `gpt-4o-mini` instead of `gpt-4o` for practice runs
- Add `time.sleep(1)` between calls in tight loops

### LangSmith traces not appearing
- Confirm `LANGSMITH_API_KEY` and `LANGSMITH_PROJECT` are set
- Make sure `langsmith` package is installed: `pip install langsmith`

## Vector DB Issues

### ChromaDB `RuntimeError: Failed to connect`
- For file-based Chroma: no server needed, just use `chromadb.Client()`
- For server mode: run `chroma run --host localhost --port 8000`

### Embeddings are slow
- Use `text-embedding-3-small` instead of `large`
- Pre-index documents once and persist to disk

## MCP Issues

### `ConnectionRefusedError` on MCP client
- Make sure the MCP server is running before connecting
- Check the port configured in `shared/mcp_client.py`

## Windows-Specific

### Path issues with backslashes
- Use `pathlib.Path` everywhere instead of raw strings
- `from pathlib import Path; Path("data") / "tickets"`

### `venv\Scripts\Activate.ps1` blocked by execution policy
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## pytest Issues

### Tests import errors
- Run pytest from the repo root, not from inside a module folder
- Make sure `.venv` is activated

### Async tests failing
- Check `asyncio_mode = "auto"` is in `pyproject.toml`
- Use `pytest-asyncio>=0.23.0`
