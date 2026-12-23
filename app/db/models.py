import uuid
from datetime import datetime
from typing import Any, Dict, List, Optional

from sqlalchemy import (
    JSON,
    DateTime,
    Enum as SQLEnum,
    ForeignKey,
    String,
    Text,
    func,
)
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from app.schemas.enums import (
    JobStageEnum,
    JobStatusEnum,
    StanceEnum,
    VerdictEnum,
)


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(50), default="user", nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    claims: Mapped[List["Claim"]] = relationship(back_populates="user")


class Claim(Base):
    __tablename__ = "claims"

    id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    text: Mapped[str] = mapped_column(Text, nullable=False)
    text_hash: Mapped[str] = mapped_column(String(64), index=True, nullable=False)
    language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)
    input_type: Mapped[str] = mapped_column(String(50), default="text", nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    user: Mapped["User"] = relationship(back_populates="claims")
    verifications: Mapped[List["Verification"]] = relationship(back_populates="claim")


class Verification(Base):
    __tablename__ = "verifications"

    id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    claim_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey("claims.id", ondelete="CASCADE"),
        nullable=False,
    )
    status: Mapped[JobStatusEnum] = mapped_column(
        SQLEnum(JobStatusEnum, name="job_status_enum", create_type=False),
        default=JobStatusEnum.QUEUED,
        nullable=False,
    )
    stage: Mapped[JobStageEnum] = mapped_column(
        SQLEnum(JobStageEnum, name="job_stage_enum", create_type=False),
        default=JobStageEnum.QUEUED,
        nullable=False,
    )
    verdict: Mapped[Optional[VerdictEnum]] = mapped_column(
        SQLEnum(VerdictEnum, name="verdict_enum", create_type=False),
        nullable=True,
    )
    confidence: Mapped[Optional[float]] = mapped_column(nullable=True)
    model_version: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    weights_config: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
    error: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    finished_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)

    claim: Mapped["Claim"] = relationship(back_populates="verifications")
    evidence_items: Mapped[List["EvidenceItem"]] = relationship(
        back_populates="verification", cascade="all, delete-orphan"
    )


class EvidenceItem(Base):
    __tablename__ = "evidence_items"

    id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    verification_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey("verifications.id", ondelete="CASCADE"),
        nullable=False,
    )
    source_url: Mapped[str] = mapped_column(Text, nullable=False)
    domain: Mapped[str] = mapped_column(String(255), nullable=False)
    snippet: Mapped[str] = mapped_column(Text, nullable=False)
    relevance: Mapped[float] = mapped_column(nullable=False)
    credibility: Mapped[float] = mapped_column(nullable=False)
    stance: Mapped[StanceEnum] = mapped_column(
        SQLEnum(StanceEnum, name="stance_enum", create_type=False),
        nullable=False,
    )
    stance_confidence: Mapped[float] = mapped_column(nullable=False)
    weight: Mapped[float] = mapped_column(nullable=False)

    verification: Mapped["Verification"] = relationship(back_populates="evidence_items")


class Source(Base):
    __tablename__ = "sources"

    domain: Mapped[str] = mapped_column(String(255), primary_key=True)
    credibility_score: Mapped[float] = mapped_column(default=0.5, nullable=False)
    reasons: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )
