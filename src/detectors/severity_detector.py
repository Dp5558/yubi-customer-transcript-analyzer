import re


SEVERITY_PATTERNS = {
    "high": [
        r"\bscam\b",
        r"\bfraud\b",
        r"\bstolen\b",
        r"\bunauthorized\b",
        r"\bhacked\b",
        r"\baccount compromised\b",
        r"\burgent\b",
        r"\bemergency\b",
    ],
    "medium": [
        r"\bfailed\b",
        r"\berror\b",
        r"\bissue\b",
        r"\bproblem\b",
        r"\bnot working\b",
        r"\bdelay\b",
        r"\bwrong\b",
    ],
}


def detect_severity(text: str) -> str:
    """Detect the severity level of a customer issue."""

    normalized_text = text.lower().strip()

    for pattern in SEVERITY_PATTERNS["high"]:
        if re.search(pattern, normalized_text):
            return "high"

    for pattern in SEVERITY_PATTERNS["medium"]:
        if re.search(pattern, normalized_text):
            return "medium"

    return "low"