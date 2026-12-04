import re

from src.detectors.pii_detector import PII_PATTERNS


REPLACEMENTS = {
    "phone": "[PHONE]",
    "email": "[EMAIL]",
    "aadhaar": "[AADHAAR]",
    "pan": "[PAN]",
}


def redact_pii(text: str) -> str:
    """Replace detected PII with safe placeholder labels."""

    redacted_text = text

    for pii_type, pattern in PII_PATTERNS.items():
        replacement = REPLACEMENTS[pii_type]
        redacted_text = pattern.sub(replacement, redacted_text)

    return redacted_text