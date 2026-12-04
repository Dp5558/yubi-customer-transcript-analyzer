import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000/process"


st.set_page_config(
    page_title="YUBI Customer Transcript Analyzer",
    page_icon="🛡️",
    layout="wide",
)


st.title("🛡️ YUBI Customer Transcript Analyzer")
st.write("Analyze customer transcripts for PII, intent, and severity.")


transcript = st.text_area(
    "Enter Customer Transcript",
    placeholder="Example: My payment failed and my phone number is 9876543210.",
    height=180,
)


if st.button("Analyze Transcript"):
    if not transcript.strip():
        st.warning("Please enter a transcript.")
    else:
        try:
            response = requests.post(
                API_URL,
                json={"transcript": transcript},
                timeout=10,
            )

            if response.status_code == 200:
                result = response.json()

                st.success("Transcript analyzed successfully!")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric("Intent", result["intent"])

                with col2:
                    st.metric("Severity", result["severity"])

                with col3:
                    st.metric(
                        "PII Detected",
                        len(result["pii"]),
                    )

                st.subheader("Redacted Transcript")
                st.info(result["redacted_text"])

                st.subheader("Detected PII")

                if result["pii"]:
                    st.json(result["pii"])
                else:
                    st.write("No PII detected.")

                with st.expander("View Processing Details"):
                    st.write("**Original Text:**")
                    st.write(result["original_text"])

                    st.write("**Cleaned Text:**")
                    st.write(result["cleaned_text"])

            else:
                st.error(
                    f"API request failed: {response.status_code}"
                )

        except requests.exceptions.ConnectionError:
            st.error(
                "Could not connect to the YUBI API. "
                "Make sure FastAPI is running."
            )