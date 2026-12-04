from typing import Dict, List
import re


MAX_TRANSCRIPT_LENGTH = 100_000


def check_invariants(transcript: str) -> Dict[str, object]:
    """
    Check safety and validity invariants for a customer transcript.
    """

    issues: List[str] = []

    # Invariant 1: transcript must be a string
    if not isinstance(transcript, str):
        issues.append("Transcript must be a string")
        return {
            "passed": False,
            "issues": issues,
        }

    # Invariant 2: transcript must not be empty
    if not transcript.strip():
        issues.append("Transcript must not be empty")

    # Invariant 3: transcript should contain at least one word
    words = transcript.split()

    if len(words) == 0:
        issues.append("Transcript must contain at least one word")

    # Invariant 4: transcript should not contain excessive spaces/tabs
    # Normal line breaks are allowed.
    if re.search(r"[ \t]{2,}", transcript):
        issues.append("Transcript contains excessive whitespace")

    # Invariant 5: prevent unexpectedly large inputs
    if len(transcript) > MAX_TRANSCRIPT_LENGTH:
        issues.append("Transcript exceeds maximum allowed length")

    return {
        "passed": len(issues) == 0,
        "issues": issues,
    }