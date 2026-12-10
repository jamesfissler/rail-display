# Project context

- Project: rail-display, a concise viewer for UK train times.
- Author: James Fissler. Licence: MIT.
- Planned data source: Realtime Trains web API.
- API specification: https://realtimetrains.github.io/api-specification/
- Keep visible Realtime Trains credit linking to https://www.realtimetrains.co.uk/
  in the README.
- The repository currently contains development scaffolding only. No API client
  or application behaviour has been implemented. Keep this AGENTS.md file up to date as development progresses.

# Development

- Use uv for Python versions, environments, dependencies, and command execution.
- Python baseline is 3.12; use the src layout and the rail_display package.
- Commit pyproject.toml, uv.lock, and .python-version. Do not commit .venv.
- Run `uv sync --locked` to install the reproducible development environment.
- Use `uv add` for runtime dependencies and `uv add --dev` for development tools.
- Keep strict mypy checking enabled. Annotate new functions and avoid untyped
  boundaries, blanket ignores, and unjustified Any types.
- Before completing changes run:
  - `uv run ruff check .`
  - `uv run ruff format --check .`
  - `uv run mypy`
  - `uv run pytest`
- Add relevant pytest tests for behaviour as it is implemented. Tests must run
  without live API credentials; mock external requests.
- Use the click package for any cli utilities or external entrypoints.
- CI/CD is handled by GitHub. Ensure GitHub actions workflows are kept up to date as features are added and ensure we have test coverage.

# Credentials and external data

- Never put real API usernames, passwords, keys, or tokens in source, tests,
  fixtures, documentation, logs, or tracked configuration.
- Future API code should read credentials from runtime environment variables
  (RTT_API_USERNAME and RTT_API_PASSWORD) or an external secret manager.
- Local .env files are ignored; Python does not automatically load them. Any
  future dotenv support must be explicit. Examples must contain placeholders only.
- Check the API specification and provider terms before implementing requests.
