# YUBI Customer Transcript Analyzer

A lightweight customer service transcript analysis system that processes customer transcripts, detects and redacts Personally Identifiable Information (PII), identifies customer intent, classifies issue severity, audits transcript quality, validates pipeline invariants, and generates a summary.

## Features

- Transcript normalization
- PII detection
- Automatic PII redaction
- Customer intent classification
- Severity classification
- Transcript auditing
- Invariant validation
- Summary generation
- FastAPI backend
- Streamlit dashboard
- Automated testing with Pytest

## Supported PII

The system currently detects and redacts:

- Phone numbers
- Email addresses

Detected PII is replaced with safe placeholders:

- `[PHONE]`
- `[EMAIL]`

### Example

**Input:**

```text
My payment failed. Please contact me at 9876543210 or test@example.com.
```

**Redacted output:**

```text
my payment failed. please contact me at [PHONE] or [EMAIL].
```

## Supported Customer Intents

The system detects the following customer intents:

- Payment failure
- Refund request
- Duplicate charge
- Card issue
- Account access
- Account closure
- Fraud
- Unknown

## Severity Classification

Customer issues are classified into three severity levels:

- Low
- Medium
- High

Examples of high-severity issues include:

- Fraud
- Unauthorized transactions
- Hacked accounts
- Stolen information
- Account compromise

## Transcript Processing Pipeline

```text
Customer Transcript
        |
        v
Transcript Normalization
        |
        v
PII Detection
        |
        v
PII Redaction
        |
        +----------------------+
        |                      |
        v                      v
Intent Detection       Severity Detection
        |                      |
        +----------+-----------+
                   |
                   v
            Transcript Audit
                   |
                   v
          Invariant Validation
                   |
                   v
           Summary Generation
                   |
          +--------+--------+
          |                 |
          v                 v
      FastAPI API      Streamlit Dashboard
```

## System Components

### 1. Transcript Normalization

Cleans and standardizes the incoming customer transcript before further processing.

### 2. PII Detection

Detects sensitive information such as:

- Phone numbers
- Email addresses

### 3. PII Redaction

Replaces detected PII with safe placeholders.

Example:

```text
9876543210
```

becomes:

```text
[PHONE]
```

and:

```text
test@example.com
```

becomes:

```text
[EMAIL]
```

### 4. Intent Detection

Identifies the customer's primary issue, such as payment failure, refund request, card issue, or account access.

### 5. Severity Detection

Classifies the customer issue as:

```text
low
medium
high
```

### 6. Transcript Audit

Checks the processed transcript for basic validity and reports issues and word count.

Example:

```json
{
  "valid": true,
  "issues": [],
  "word_count": 10
}
```

### 7. Invariant Validation

Validates that the processing pipeline satisfies the defined invariants.

Example:

```json
{
  "passed": true,
  "issues": []
}
```

### 8. Summary Generation

Generates a summary from the redacted transcript.

## FastAPI Backend

The project provides a FastAPI backend for processing customer transcripts through the pipeline.

### Example Input

```json
{
  "text": "My payment failed. Please contact me at 9876543210 or test@example.com."
}
```

### Example Response

```json
{
  "original_text": "My payment failed. Please contact me at 9876543210 or test@example.com.",
  "cleaned_text": "my payment failed. please contact me at 9876543210 or test@example.com.",
  "redacted_text": "my payment failed. please contact me at [PHONE] or [EMAIL].",
  "pii": {
    "phone": [
      "9876543210"
    ],
    "email": [
      "test@example.com"
    ]
  },
  "intent": "payment_failure",
  "severity": "medium"
}
```

## Streamlit Dashboard

The project includes a Streamlit dashboard for interactive transcript analysis.

The dashboard displays:

- Cleaned transcript
- Detected PII
- Redacted transcript
- Customer intent
- Severity
- Audit result
- Invariant check
- Generated summary

### Run the Dashboard

From the project root:

```powershell
streamlit run src\dashboard\app.py
```

The application will be available at:

```text
http://localhost:8501
```

## Example Dashboard Workflow

Enter:

```text
My payment failed. Please contact me at 9876543210 or test@example.com.
```

Click:

```text
Process Transcript
```

The dashboard produces:

```text
Cleaned Transcript:
my payment failed. please contact me at 9876543210 or test@example.com.

PII:
phone: 9876543210
email: test@example.com

Redacted Transcript:
my payment failed. please contact me at [PHONE] or [EMAIL].

Customer Intent:
payment_failure

Severity:
medium
```

It also displays the audit result, invariant check, and generated summary.

## Installation

### 1. Create a Virtual Environment

```powershell
python -m venv .venv
```

### 2. Activate the Virtual Environment

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

## Running the Project

### Streamlit Dashboard

From the project root:

```powershell
streamlit run src\dashboard\app.py
```

### Automated Tests

Run:

```powershell
pytest -q
```

## Testing

The project uses Pytest for automated testing.

Current test result:

```text
4 passed in 0.07s
```

All available automated tests are currently passing.

## Validation Flow

The complete processing workflow is:

1. Receive customer transcript.
2. Normalize the transcript.
3. Detect PII.
4. Redact sensitive information.
5. Detect customer intent.
6. Classify issue severity.
7. Audit the transcript.
8. Validate pipeline invariants.
9. Generate a summary.
10. Display the results through the API or Streamlit dashboard.

## Technologies Used

- Python
- FastAPI
- Streamlit
- Pytest
- Regular Expressions
- Uvicorn

## Security and Privacy

The system is designed to reduce exposure of sensitive customer information during transcript processing.

Detected phone numbers and email addresses are replaced with placeholders in the redacted transcript.

For example:

```text
9876543210
```

becomes:

```text
[PHONE]
```

and:

```text
test@example.com
```

becomes:

```text
[EMAIL]
```

Downstream intent, severity, audit, and summary processing uses the redacted transcript where applicable.

## Project Status

The core customer transcript processing pipeline, PII detection and redaction, intent classification, severity classification, audit, invariant validation, summary generation, Streamlit dashboard, and automated tests are implemented.

### Test Status

```text
4 passed in 0.07s
```

The Streamlit dashboard has also been successfully tested with a sample customer transcript containing both a phone number and an email address.