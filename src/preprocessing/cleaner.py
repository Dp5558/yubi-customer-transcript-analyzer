import re


def normalize_transcript(text: str) -> str:
    """
    Normalize an AI voice-agent transcript.

    Operations:
    - Convert to lowercase
    - Remove extra spaces
    - Normalize line breaks
    """
    if not isinstance(text, str):
        raise TypeError("Transcript must be a string")

    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_transcript(text: str) -> list[str]:
    """
    Split a normalized transcript into individual lines.
    """
    if not isinstance(text, str):
        raise TypeError("Transcript must be a string")

    return [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]