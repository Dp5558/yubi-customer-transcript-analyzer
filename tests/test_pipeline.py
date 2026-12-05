from src.pipeline import process_transcript


def test_payment_failure_with_phone():
    result = process_transcript(
        "My payment failed and my phone is 9876543210."
    )

    assert result["intent"] == "payment_failure"
    assert result["severity"] == "medium"
    assert "phone" in result["pii"]
    assert "[PHONE]" in result["redacted_text"]


def test_account_closure_with_email():
    result = process_transcript(
        "I want to close my account. My email is test@gmail.com."
    )

    assert result["intent"] == "account_closure"
    assert "email" in result["pii"]
    assert "[EMAIL]" in result["redacted_text"]


def test_fraud_high_severity():
    result = process_transcript(
        "Someone hacked my account and there is fraud."
    )

    assert result["severity"] == "high"


def test_multiple_pii():
    result = process_transcript(
        "My email is test@gmail.com, "
        "phone is 9876543210, "
        "PAN is ABCDE1234F."
    )

    assert "email" in result["pii"]
    assert "phone" in result["pii"]
    assert "pan" in result["pii"]

    assert "[EMAIL]" in result["redacted_text"]
    assert "[PHONE]" in result["redacted_text"]
    assert "[PAN]" in result["redacted_text"]

import pytest

from src.pipeline import process_transcript


def test_empty_transcript_rejected():
    with pytest.raises(ValueError, match="Transcript must not be empty"):
        process_transcript("")


def test_whitespace_only_transcript_rejected():
    with pytest.raises(ValueError, match="Transcript must not be empty"):
        process_transcript("   ")


def test_non_string_transcript_rejected():
    with pytest.raises(ValueError, match="Transcript must be a string"):
        process_transcript(None)


def test_excessive_whitespace_rejected():
    with pytest.raises(ValueError, match="excessive whitespace"):
        process_transcript("My payment   failed")


def test_oversized_transcript_rejected():
    oversized_text = "payment failed " * 10_000

    with pytest.raises(ValueError, match="maximum allowed length"):
        process_transcript(oversized_text)

def test_payment_failure_with_words_between():
    result = process_transcript(
        "My payment yesterday but it failed."
    )

    assert result["intent"] == "payment_failure"