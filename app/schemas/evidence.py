from pydantic import BaseModel, Field, HttpUrl

from app.schemas.enums import StanceEnum


class EvidenceItem(BaseModel):
    source_url: HttpUrl
    domain: str
    snippet: str
    relevance: float = Field(..., ge=0, le=1)
    credibility: float = Field(..., ge=0, le=1)
    stance: StanceEnum
    stance_confidence: float = Field(..., ge=0, le=1)
    weight: float = Field(..., ge=0, le=1)
