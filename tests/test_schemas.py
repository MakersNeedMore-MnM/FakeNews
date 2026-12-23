from datetime import datetime
from uuid import uuid4

import pytest
from pydantic import ValidationError

from app.schemas import (
    ClaimIn,
    EvidenceItem,
    JobStatusEnum,
    StanceEnum,
    VerdictEnum,
    VerificationResult,
)


def test_claim_in_validation():
    # Valid claim
    assert ClaimIn(text="This is a valid claim.")

    # Empty claim
    with pytest.raises(ValidationError):
        ClaimIn(text="")

    # Too long claim
    with pytest.raises(ValidationError):
        ClaimIn(text="a" * 5001)


def test_verification_result_full_cycle():
    evidence = [
        EvidenceItem(
            source_url="https://example.com/fact",
            domain="example.com",
            snippet="The evidence supports the claim.",
            relevance=0.9,
            credibility=0.85,
            stance=StanceEnum.SUPPORT,
            stance_confidence=0.95,
            weight=0.8
        )
    ]

    result = VerificationResult(
        id=uuid4(),
        status=JobStatusEnum.DONE,
        verdict=VerdictEnum.REAL,
        confidence=0.92,
        language="en",
        claim_text="Sample news claim.",
        evidence=evidence,
        explanation="The claim is supported by high-quality evidence.",
        model_version="v1.0.0",
        created_at=datetime.utcnow()
    )

    assert result.verdict == VerdictEnum.REAL
    assert len(result.evidence) == 1
    assert result.confidence == 0.92


def test_invalid_ranges():
    # Invalid confidence ( > 1.0)
    evidence = []
    with pytest.raises(ValidationError):
        VerificationResult(
            status=JobStatusEnum.DONE,
            verdict=VerdictEnum.REAL,
            confidence=1.5,  # Invalid
            language="en",
            claim_text="Test",
            evidence=evidence,
            explanation="Test",
            model_version="v1"
        )

    # Invalid evidence score
    with pytest.raises(ValidationError):
        EvidenceItem(
            source_url="https://example.com",
            domain="example.com",
            snippet="Test",
            relevance=-0.1,  # Invalid
            credibility=0.5,
            stance=StanceEnum.NEUTRAL,
            stance_confidence=0.5,
            weight=0.5
        )
