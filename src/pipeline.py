from src.preprocessing.cleaner import normalize_transcript
from src.detectors.pii_detector import detect_pii
from src.detectors.pii_redactor import redact_pii
from src.detectors.intent_detector import detect_intent
from src.detectors.severity_detector import detect_severity


def process_transcript(transcript: str) -> dict:
    """Process a customer transcript through the YUBI pipeline."""

    # 1. Clean transcript
    cleaned_text = normalize_transcript(transcript)

    # 2. Detect PII before redaction
    pii = detect_pii(cleaned_text)

    # 3. Redact PII
    redacted_text = redact_pii(cleaned_text)

    # 4. Detect customer intent
    intent = detect_intent(redacted_text)

    # 5. Detect severity
    severity = detect_severity(redacted_text)

    return {
        "original_text": transcript,
        "cleaned_text": cleaned_text,
        "redacted_text": redacted_text,
        "pii": pii,
        "intent": intent,
        "severity": severity,
    }