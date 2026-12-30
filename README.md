<div align="center">

<img src="assets/logo.svg" width="112" alt="Log Analyzer logo">

# Log Analyzer

**Analyze log severity levels and search large log files.**

[![CI](https://github.com/MahdiHasani1988/log-analyzer/actions/workflows/ci.yml/badge.svg)](https://github.com/MahdiHasani1988/log-analyzer/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/)

</div>

## Why this project?

A focused, dependency-light tool for a common developer workflow. It is designed to be easy to install, script, test, and extend.

## Features

- Count DEBUG, INFO, NOTICE, WARN, ERROR, and CRITICAL labels.
- Normalize WARNING to WARN and FATAL to CRITICAL.
- Search with regular expressions.
- Stream input and cap retained matches to bound memory use.

## Requirements

- Python 3.10+
- No third-party runtime dependencies

## Installation

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install .
```

For development:

```bash
python -m pip install -e ".[dev]"
pytest -q
python -m compileall -q src
```

## Quick start

```bash
log_analyzer application.log
log_analyzer application.log --pattern 'timeout|connection refused' --max-matches 50
```

Run `log_analyzer --help` for all available options.

## Documentation

- [Development guide](docs/DEVELOPMENT.md)
- [Changelog](CHANGELOG.md)
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)

## Compatibility

The project targets Python 3.10 and newer. CI is configured for Windows, macOS, and Linux across Python 3.10–3.13.

## Project status

**Early development — version 0.1.0.** The API and command-line interface may evolve. Please review the limitations and test the tool against your own data before relying on it in production.

## Contributing

Bug reports, feature proposals, documentation improvements, and code contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and use the issue templates.

## License

MIT. See [LICENSE](LICENSE).
