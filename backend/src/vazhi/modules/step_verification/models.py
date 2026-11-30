"""Immutable models for step evidence and verification results."""

from dataclasses import dataclass
from enum import StrEnum


class EvidenceReportError(ValueError):
    """Raised when a structured evidence report is malformed."""


class VerificationContextError(ValueError):
    """Raised when the workflow or current step context is inconsistent."""


class EvidenceKind(StrEnum):
    OUTCOME_REPORTED = "outcome_reported"
    RECOVERY_TRIGGER_REPORTED = "recovery_trigger_reported"
    UNCERTAIN = "uncertain"


class VerificationStatus(StrEnum):
    SUFFICIENT = "sufficient"
    INSUFFICIENT = "insufficient"
    UNCERTAIN = "uncertain"
    FAILED = "failed"


class EvidenceProvenance(StrEnum):
    USER_REPORTED = "user_reported"


@dataclass(frozen=True, slots=True)
class EvidenceReport:
    kind: EvidenceKind
    identifier: str | None = None


@dataclass(frozen=True, slots=True)
class VerificationResult:
    status: VerificationStatus
    provenance: EvidenceProvenance
    matched_trigger_id: str | None = None
