from typing import Dict, List
import re


def check_invariants(transcript: str) -> Dict[str, object]:
    """
    Check basic invariants that a valid transcript should satisfy.
    """

    issues: List[str] = []

    # Invariant 1: transcript must not be empty
    if not transcript or not transcript.strip():
        issues.append("Transcript must not be empty")

    # Invariant 2: transcript should contain at least one word
    words = transcript.split()

    if len(words) == 0:
        issues.append("Transcript must contain at least one word")

    # Invariant 3: transcript should not contain excessive spaces/tabs
    # Normal line breaks are allowed.
    if re.search(r"[ \t]{2,}", transcript):
        issues.append("Transcript contains excessive whitespace")

    return {
        "passed": len(issues) == 0,
        "issues": issues,
    }