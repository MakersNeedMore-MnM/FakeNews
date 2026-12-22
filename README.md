# Fake News Detection with Evidence Retrieval

AI-powered platform that checks news claims, retrieves evidence and returns a verdict
(Real / Fake / Misleading / Insufficient evidence) with a confidence score.

## Quick start (10 minutes)

Requirements: Git, Docker Desktop (or Docker + Compose).

```bash
git clone https://github.com/MakersNeedMore-MnM/FakeNews.git
cd FakeNews
cp .env.example .env
docker compose up --build
```

Then open:

- API docs (Swagger): http://localhost:8000/docs
- Health check:       http://localhost:8000/health
- Readiness check:    http://localhost:8000/ready  (checks Postgres and Redis)
- File storage: undecided (MinIO public images were withdrawn; decide before the upload feature)

Stop everything with `docker compose down`.

## Project layout

```
app/            backend code (FastAPI)
  api/          route handlers
  core/         config, logging, security
tests/          pytest tests
docs/           architecture and API notes
DECISIONS.md    tech stack decisions and reasons
```

## Stack (see DECISIONS.md)

FastAPI, PostgreSQL + pgvector, Redis, File storage: undecided (MinIO public images were withdrawn; decide before the upload feature), Celery (coming in Week 1 Day 4), Docker Compose.

## Working rules

- Never push directly to `main`. Create a branch, open a pull request, get one review.
- Branch names: `feature/short-name`, `fix/short-name`.
- Commit style: `feat: add url extractor`, `fix: handle empty text`.
- Run `make lint` and `make test` before opening a PR.
- Never commit secrets. Use `.env` (ignored by git); keep `.env.example` updated.

## Useful commands

```bash
make up      # start all services
make down    # stop all services
make test    # run tests
make lint    # check code style
```
