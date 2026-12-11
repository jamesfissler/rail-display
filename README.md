# rail-display

A concise viewer for UK train times using train data provided by **[Realtime Trains](https://www.realtimetrains.co.uk/)**.
This project depends on their data; see the
[Realtime Trains API specification](https://realtimetrains.github.io/api-specification/). To use this project you will need an API subscription to that data, with the appropriate licence type for your use case.

## Development setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/).

If uv is installed in `~/.local/bin`, ensure that directory is on your `PATH`
(for example, `export PATH="$HOME/.local/bin:$PATH"`).

Then install the project environment:

```sh
uv sync --locked
```

uv uses the Python 3.12 version selected by `.python-version`, creates `.venv`, and
installs the project and development tools from `uv.lock`. No manual virtual
environment activation is needed.

```sh
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
```

Ruff checks lint and formatting rules, mypy runs in strict mode, and pytest runs
the tests. These checks also run in GitHub Actions. Use `uv run ruff format .` to
apply formatting. The initial test verifies package installation.

Use `uv add <package>` for runtime dependencies and `uv add --dev <package>` for
development dependencies. Commit both `pyproject.toml` and `uv.lock` when changing
dependencies. See [AGENTS.md](AGENTS.md) for development guidance.

## API credentials

Never commit API credentials. Future API access will use `RTT_API_USERNAME` and
`RTT_API_PASSWORD` supplied through the runtime environment or an external secret
manager. No credentials are needed for the current setup or tests.

Local `.env` files are ignored by Git, but are not loaded automatically. Keep all
real credentials out of source code, examples, test fixtures, and logs.

## Licence

[MIT](LICENSE). Copyright 2026 James Fissler.
