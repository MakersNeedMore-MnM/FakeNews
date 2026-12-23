from enum import Enum


class JobStatusEnum(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    DONE = "done"
    FAILED = "failed"


class JobStageEnum(str, Enum):
    QUEUED = "queued"
    EXTRACTING = "extracting"
    RETRIEVING = "retrieving"
    ALIGNING = "aligning"
    SCORING = "scoring"
    DONE = "done"


class StanceEnum(str, Enum):
    SUPPORT = "support"
    REFUTE = "refute"
    NEUTRAL = "neutral"


class VerdictEnum(str, Enum):
    REAL = "real"
    FAKE = "fake"
    MISLEADING = "misleading"
    INSUFFICIENT = "insufficient"
