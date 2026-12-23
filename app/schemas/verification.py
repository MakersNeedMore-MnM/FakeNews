from datetime import datetime
from typing import List, Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from app.schemas.enums import JobStatusEnum, VerdictEnum
from app.schemas.evidence import EvidenceItem


class VerificationResult(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    status: JobStatusEnum
    verdict: VerdictEnum
    confidence: float = Field(..., ge=0, le=1)
    language: str = Field(..., min_length=2, max_length=10)
    claim_text: str
    extracted_text: Optional[str] = None
    evidence: List[EvidenceItem]
    explanation: str
    model_version: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
