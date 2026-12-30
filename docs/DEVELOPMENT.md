# Development guide

## Local setup

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Quality checks

```bash
pytest -q
python -m compileall -q src
```

## Release checklist

1. Update the version in `pyproject.toml`.
2. Update `CHANGELOG.md`.
3. Run the full test suite on supported platforms.
4. Create a Git tag such as `v0.2.0`.
5. Publish GitHub Release notes describing user-visible changes.
