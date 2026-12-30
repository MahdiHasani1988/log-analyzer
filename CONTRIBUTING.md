# Contributing

Thanks for considering a contribution.

## Before opening an issue
- Search existing issues.
- Include a minimal reproducible example.
- Remove credentials, tokens, private data, and proprietary files.

## Development setup
```bash
python -m pip install -e ".[dev]"
pytest -q
python -m compileall -q src
```

## Pull requests
- Keep changes focused.
- Add or update tests.
- Update documentation and `CHANGELOG.md` when behavior changes.
- Explain compatibility impact and validation performed.

By submitting a contribution, you agree that it may be distributed under this repository's MIT license.
