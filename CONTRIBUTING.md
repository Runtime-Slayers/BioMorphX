# Contributing to BioMorphX

Thank you for your interest in contributing to `Runtime-Slayers/BioMorphX`!

## How to Contribute

1. Fork the repository and create a topic branch from `main`.
2. Install development dependencies (`pip install -e ".[dev]"` or `pip install -r requirements.txt pytest ruff mypy`).
3. Make focused, well-tested changes following the repository style (`ruff check .`, `mypy .`).
4. Run the test suite (`pytest`) and ensure all tests pass with no regressions.
5. Open a Pull Request describing the problem, solution, and verification results.

## Coding Standards

- Follow PEP 8 formatting (line length ≤ 100, configured in `pyproject.toml`).
- Include type annotations where practical and docstrings for public APIs.
- Add unit tests for new features or bug fixes.

## Code Review & Security

- All Pull Requests run automated CI, CodeQL static analysis, and OpenSSF Scorecard checks.
- For security vulnerabilities, **do not** open a public issue — follow [SECURITY.md](SECURITY.md).
- By contributing, you agree that your contributions will be licensed under the repository's existing license (`LICENSE`).

## Code of Conduct

Please read and follow our [Code of Conduct](CODE_OF_CONDUCT.md).
