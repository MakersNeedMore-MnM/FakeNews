from fastapi import FastAPI

from app.api import health

app = FastAPI(
    title="Fake News Detection with Evidence Retrieval",
    version="0.1.0",
    description="Backend API: verify claims, retrieve evidence, return verdicts.",
)

app.include_router(health.router)


@app.get("/")
def root() -> dict:
    return {"name": "fakenews-api", "docs": "/docs"}
