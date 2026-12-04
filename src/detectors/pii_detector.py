import re


PII_PATTERNS = {
    "phone": re.compile(r"\b(?:\+91[-\s]?)?[6-9]\d{9}\b"),
    "email": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "aadhaar": re.compile(r"\b\d{4}[-\s]?\d{4}[-\s]?\d{4}\b"),
    "pan": re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b", re.IGNORECASE),
}


def detect_pii(text: str) -> dict:
    """Detect common PII patterns in a transcript."""

    findings = {}

    for pii_type, pattern in PII_PATTERNS.items():
        matches = pattern.findall(text)

        if matches:
            findings[pii_type] = matches

    return findings