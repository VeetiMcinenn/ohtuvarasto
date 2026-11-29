# Ohtuvarasto

A small warehouse inventory application with a Flask web interface.

## Run the application

Install dependencies and start the development server with [uv](https://docs.astral.sh/uv/):

```bash
uv sync
uv run flask --app src.app run --debug
```

Then open <http://127.0.0.1:5000>. You can create named warehouses with a capacity, see their stock and remaining space, and add or remove stock. Warehouse data is kept in memory and will reset when the server stops.

## Run tests

```bash
uv run pytest
```

[![GHA workflow Badge](https://github.com/VeetiMcinenn/ohtuvarasto/actions/workflows/main.yml/badge.svg)](https://github.com/VeetiMcinenn/ohtuvarasto/actions)
[![codecov](https://codecov.io/github/VeetiMcinenn/ohtuvarasto/graph/badge.svg?token=FGUU9F8ARK)](https://codecov.io/github/VeetiMcinenn/ohtuvarasto)
