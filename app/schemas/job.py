from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from app.schemas.enums import JobStageEnum, JobStatusEnum


class JobStatus(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    status: JobStatusEnum
    stage: JobStageEnum
    progress: int = Field(..., ge=0, le=100)
    error: Optional[str] = None
