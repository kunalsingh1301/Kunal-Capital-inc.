# Document Copilot backend

FastAPI service. Run all commands from `backend/`.

## Setup

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
cp -n .env.example .env   # then fill in your Supabase and OpenAI values
```

The app won't start if a required variable is missing. Settings live in `app/config.py`.

## Run

```bash
uv run uvicorn app.main:app --reload
```

- Health check: http://localhost:8000/health
- API docs: http://localhost:8000/docs

Stop with `Ctrl+C`. If you see `address already in use`, stop the other running copy or add `--port 8001`.

## Database migrations

Tables are defined in `app/database/models/`. After changing one:

```bash
uv run alembic revision --autogenerate -m "describe the change"   # writes a migration
uv run alembic upgrade head                                       # applies it to the database
```

Review the new file in `alembic/versions/` before applying it.

## Everyday commands

| Task | Command |
| --- | --- |
| Add a package | `uv add <package>` |
| Add a dev-only package | `uv add --dev <package>` |
| Lint | `uv run ruff check .` |
| Format | `uv run ruff format .` |

More detail: [backend setup guide](../docs/guides/backend-setup.md).
