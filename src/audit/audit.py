from typing import Dict, List


def audit_transcript(transcript: str) -> Dict[str, object]:
    """
    Perform basic quality checks on a cleaned transcript.
    """

    issues: List[str] = []

    if not transcript or not transcript.strip():
        issues.append("Transcript is empty")

    words = transcript.split()

    if len(words) < 3:
        issues.append("Transcript is too short")

    return {
        "valid": len(issues) == 0,
        "issues": issues,
        "word_count": len(words),
    }