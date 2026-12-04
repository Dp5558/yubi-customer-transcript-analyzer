from typing import Dict


def generate_summary(transcript: str) -> Dict[str, object]:
    """
    Generate a concise structured summary from a transcript.
    """

    words = transcript.split()
    text = transcript.strip().lower()

    if not text:
        summary = "No transcript content available."

    elif "charged twice" in text or "duplicate charge" in text:
        if "refund" in text:
            summary = (
                "Customer reported being charged twice for an order "
                "and requested a refund."
            )
        else:
            summary = "Customer reported a duplicate charge for an order."

    elif "refund" in text:
        summary = "Customer requested a refund for an order."

    elif "payment" in text or "paid" in text or "charge" in text:
        summary = "Customer reported an issue related to a payment or charge."

    elif "cancel" in text or "cancellation" in text:
        summary = "Customer requested order cancellation."

    elif "delivery" in text or "delivered" in text or "shipment" in text:
        summary = "Customer reported an issue related to order delivery."

    else:
        # Keep the first complete sentence for generic transcripts.
        first_sentence = transcript.strip().split(".")[0].strip()

        if first_sentence:
            summary = first_sentence
            if not summary.endswith("."):
                summary += "."
        else:
            summary = "Customer contacted support regarding an issue."

    return {
        "original_transcript": transcript,
        "word_count": len(words),
        "summary": summary,
    }