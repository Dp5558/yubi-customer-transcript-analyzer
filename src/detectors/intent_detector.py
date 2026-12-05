import re


INTENT_PATTERNS = {
    "account_closure": [
        r"\bclose my account\b",
        r"\bdelete my account\b",
        r"\bcancel my account\b",
        r"\baccount closure\b",
    ],

    "payment_failure": [
        r"\bpayment failed\b",
        r"\bpayment failure\b",
        r"\bfailed payment\b",
        r"\btransaction failed\b",
        r"\bpayment\b.*\bfailed\b",
    ],

    "duplicate_charge": [
        r"\bcharged twice\b",
        r"\bcharged two times\b",
        r"\bduplicate charge\b",
        r"\bduplicate payment\b",
    ],

    "refund": [
        r"\bwant a refund\b",
        r"\bneed a refund\b",
        r"\brefund\b",
        r"\bget my money back\b",
    ],

    "card_issue": [
        r"\bcard is not working\b",
        r"\bcard not working\b",
        r"\bcard issue\b",
        r"\bproblem with my card\b",
    ],
    
    "account_access": [
        r"\bunable to access my account\b",
        r"\bunable to login\b",
        r"\bunable to log in\b",
        r"\bcannot login\b",
        r"\bcannot log in\b",
        r"\bcan't login\b",
        r"\bcan't log in\b",
        r"\baccount access\b",
        r"\bcan't access my account\b",
        r"\bcannot access my account\b",
        r"\bforgot my password\b",
        r"\breset my password\b",
        r"\bpassword reset\b",
        r"\blogin issue\b",
        r"\blogin problem\b",
    ],

    "fraud": [
        r"\bfraud\b",
        r"\bfraudulent\b",
        r"\bscam\b",
        r"\bscammed\b",
        r"\bhacked\b",
        r"\bhack(ed|ing)?\b",
        r"\bunauthorized transaction\b",
        r"\bunauthorized payment\b",
        r"\bunauthorized charge\b",
        r"\bsuspicious transaction\b",
        r"\bsuspicious payment\b",
        r"\bsomeone accessed my account\b",
        r"\bsomeone used my account\b",
    ],
}


def detect_intent(text: str) -> str:
    """Detect the most relevant customer intent."""

    normalized_text = text.lower().strip()

    for intent, patterns in INTENT_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, normalized_text):
                return intent

    return "unknown"