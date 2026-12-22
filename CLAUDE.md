# Fake News Detection - Backend

AI-powered platform to verify claims, retrieve evidence, and return verdicts (Real, Fake, Misleading, Insufficient evidence).

## Tech Stack
- **Framework**: FastAPI (Python 3.11+)
- **Database**: PostgreSQL with `pgvector`
- **Cache/Queue**: Redis
- **Storage**: File storage: undecided (MinIO public images were withdrawn; decide before the upload feature)
- **Task Queue**: Celery (Planned)
- **Containerization**: Docker & Docker Compose

## Folder Layout
- `app/`: Backend source code
    - `api/`: Route handlers (endpoints)
    - `core/`: Configuration, security, and global settings
- `tests/`: Pytest suite
- `docs/`: Architecture and API documentation
- `DECISIONS.md`: Log of technical choices and justifications

## Common Commands
- `make up`: Start all services via Docker Compose
- `make down`: Stop all services
- `make test`: Run pytest suite
- `make lint`: Run ruff for linting and code style
- `docker compose logs -f api`: View API logs

## Coding Rules
- **Type Hints**: Mandatory for all function signatures and complex variables.
- **PRs**: Keep Pull Requests small and focused on a single feature or fix.
- **Testing**: Every new module or logic change must include corresponding tests in `tests/`.
- **Security**: 
    - Never commit `.env` files or secrets to version control.
    - Use `.env.example` as a template for required environment variables.
    - Validate all external input using Pydantic models.
- **Style**: Follow PEP 8 (enforced by `ruff`).
- **Async**: Use `async/await` for I/O bound operations (API calls, DB queries).
