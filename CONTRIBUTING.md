# Contributing

Contributions are welcome. To get set up:

- Fork and clone the repository
- `uv sync` to install the environment, then `uv run pre-commit install`
- Make your changes and add tests for them
- Run `make check` (lockfile, pre-commit/ruff, mypy) and `make test`
- Open a pull request describing what you changed and why

Please keep the test suite green and the code type-annotated; CI runs ruff,
mypy and pytest across Python 3.11-3.13 on Linux, macOS and Windows.
