# mypackage

[![CI](https://github.com/guenp/modern-python/actions/workflows/ci.yml/badge.svg)](https://github.com/guenp/modern-python/actions/workflows/ci.yml)

A modern Python package scaffold.

## Installation

```sh
pip install mypackage
```

## Development

Uses [`uv`](https://docs.astral.sh/uv/) for Python and dependency management; `uv.lock` is canonical and CI runs with `UV_FROZEN=true`.

```sh
uv sync
pre-commit install

uv run pytest               # tests with 100% coverage gate
uv run ruff check           # lint
uv run ruff format --check  # format check
uv run ty check src/        # type check
uv run zensical serve       # live-preview the docs
```

Docs are authored in `docs/` (Markdown) and built with [Zensical](https://zensical.org); `docs.yml` deploys them to GitHub Pages on every push to `main`.

## License

Apache License 2.0. See [LICENSE](LICENSE).
