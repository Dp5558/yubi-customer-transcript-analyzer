
import sys
from pathlib import Path

# --------------------------------------------------
# Add project root to Python path
# --------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


import streamlit as st

from src.preprocessing.cleaner import normalize_transcript
from src.audit.audit import audit_transcript
from src.invariants.invariants import check_invariants
from src.generator.generator import generate_summary
from src.detectors.pii_detector import detect_pii
from src.detectors.pii_redactor import redact_pii
from src.detectors.intent_detector import detect_intent
from src.detectors.severity_detector import detect_severity


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="YUBI Transcript Pipeline",
    page_icon="ðŸ”",
    layout="wide",
)


# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("YUBI Customer Transcript Pipeline")

st.write(
    "Process, audit, validate, and summarize customer service transcripts."
)


# --------------------------------------------------
# Transcript Input
# --------------------------------------------------

transcript = st.text_area(
    "Enter Customer Transcript",
    height=200,
    placeholder=(
        "Example: My payment failed. "
        "Please contact me at 9876543210 or test@example.com."
    ),
)


# --------------------------------------------------
# Process Transcript
# --------------------------------------------------

if st.button("Process Transcript", type="primary"):

    if not transcript.strip():

        st.warning("Please enter a customer transcript.")

    else:

        try:

            # 1. Normalize transcript
            cleaned_text = normalize_transcript(transcript)

            # 2. Detect PII
            pii_result = detect_pii(cleaned_text)

            # 3. Redact PII
            redacted_text = redact_pii(cleaned_text)

            # 4. Detect customer intent
            intent = detect_intent(redacted_text)

            # 5. Detect severity
            severity = detect_severity(redacted_text)

            # 6. Audit transcript
            audit_result = audit_transcript(cleaned_text)

            # 7. Check invariants
            invariant_result = check_invariants(transcript)

            # 8. Generate summary
            summary = generate_summary(redacted_text)


            # --------------------------------------------------
            # Display Results
            # --------------------------------------------------

            st.success("Transcript processed successfully!")


            # Cleaned Transcript
            st.subheader("Cleaned Transcript")

            st.code(
                cleaned_text,
                language="text"
            )


            # PII Detection
            st.subheader("PII Detection")

            st.json(pii_result)


            # Redacted Transcript
            st.subheader("Redacted Transcript")

            st.code(
                redacted_text,
                language="text"
            )


            # Intent and Severity
            col1, col2 = st.columns(2)

            with col1:

                st.subheader("Customer Intent")

                st.info(intent)


            with col2:

                st.subheader("Severity")

                if severity == "high":
                    st.error(severity)

                elif severity == "medium":
                    st.warning(severity)

                else:
                    st.success(severity)


            # Audit
            st.subheader("Audit Result")

            st.json(audit_result)


            # Invariant Check
            st.subheader("Invariant Check")

            st.json(invariant_result)


            # Generated Summary
            st.subheader("Generated Summary")

            st.json(summary)


        except Exception as e:

            st.error(
                f"Processing failed: {e}"
            )

