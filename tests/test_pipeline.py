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