from sqlalchemy import inspect, text

from app.db.session import SessionLocal, engine
from app.db.models import User, Claim, Verification, EvidenceItem, Source
from app.schemas.enums import JobStatusEnum, JobStageEnum, StanceEnum, VerdictEnum


def test_database_connection():
    """Test that we can connect to the database."""
    with SessionLocal() as db:
        result = db.execute(text("SELECT 1"))
        assert result.scalar() == 1


def test_tables_exist():
    """Test that all tables were created by the migration."""
    inspector = inspect(engine)
    tables = inspector.get_table_names()

    expected_tables = ["users", "claims", "verifications", "evidence_items", "sources"]
    for table in expected_tables:
        assert table in tables, f"Table {table} not found"


def test_vector_extension_exists():
    """Test that pgvector extension is enabled."""
    with SessionLocal() as db:
        result = db.execute(text("SELECT 1 FROM pg_extension WHERE extname = 'vector'"))
        assert result.scalar() == 1


def test_insert_user():
    """Test inserting a user."""
    with SessionLocal() as db:
        user = User(
            email="test@example.com",
            password_hash="hashed_password",
            role="user"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        assert user.id is not None
        assert user.email == "test@example.com"
        assert user.role == "user"

        # Cleanup
        db.delete(user)
        db.commit()


def test_insert_claim_and_verification():
    """Test the relationship between claims and verifications."""
    with SessionLocal() as db:
        user = User(
            email="claim_test@example.com",
            password_hash="hashed",
            role="user"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        claim = Claim(
            user_id=user.id,
            text="Test claim text",
            text_hash="a" * 64,
            language="en",
            input_type="text"
        )
        db.add(claim)
        db.commit()
        db.refresh(claim)

        verification = Verification(
            claim_id=claim.id,
            status=JobStatusEnum.DONE,
            stage=JobStageEnum.DONE,
            verdict=VerdictEnum.REAL,
            confidence=0.95,
            model_version="test-v1",
            weights_config={"relevance": 0.5, "credibility": 0.5},
            finished_at=None
        )
        db.add(verification)
        db.commit()
        db.refresh(verification)

        assert verification.id is not None
        assert verification.claim_id == claim.id
        assert verification.verdict == VerdictEnum.REAL

        # Cleanup
        db.delete(verification)
        db.delete(claim)
        db.delete(user)
        db.commit()


def test_insert_evidence_item():
    """Test inserting evidence items linked to verification."""
    with SessionLocal() as db:
        # Create chain: User -> Claim -> Verification -> Evidence
        user = User(email="ev_test@example.com", password_hash="h", role="user")
        db.add(user)
        db.commit()
        db.refresh(user)

        claim = Claim(user_id=user.id, text="t", text_hash="b"*64, language="en", input_type="text")
        db.add(claim)
        db.commit()
        db.refresh(claim)

        ver = Verification(
            claim_id=claim.id,
            status=JobStatusEnum.DONE,
            stage=JobStageEnum.DONE,
            verdict=VerdictEnum.REAL,
            confidence=0.9,
            model_version="v1",
            weights_config={}
        )
        db.add(ver)
        db.commit()
        db.refresh(ver)

        evidence = EvidenceItem(
            verification_id=ver.id,
            source_url="https://example.com",
            domain="example.com",
            snippet="Test snippet",
            relevance=0.9,
            credibility=0.8,
            stance=StanceEnum.SUPPORT,
            stance_confidence=0.95,
            weight=0.85
        )
        db.add(evidence)
        db.commit()
        db.refresh(evidence)

        assert evidence.id is not None
        assert evidence.verification_id == ver.id
        assert evidence.stance == StanceEnum.SUPPORT

        # Cleanup
        db.delete(evidence)
        db.delete(ver)
        db.delete(claim)
        db.delete(user)
        db.commit()


def test_source_table():
    """Test sources table for domain credibility."""
    with SessionLocal() as db:
        source = Source(
            domain="example.com",
            credibility_score=0.85,
            reasons={"type": "manual"}
        )
        db.add(source)
        db.commit()
        db.refresh(source)

        assert source.domain == "example.com"
        assert source.credibility_score == 0.85

        # Cleanup
        db.delete(source)
        db.commit()
