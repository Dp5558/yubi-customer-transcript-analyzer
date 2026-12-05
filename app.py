import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000/process"


st.set_page_config(
    page_title="YUBI Customer Transcript Analyzer",
    page_icon="🛡️",
    layout="wide",
)


# -----------------------------
# Custom Styling
# -----------------------------
st.markdown(
    """
    <style>
    .main {
        padding-top: 1.5rem;
    }

    .yubi-header {
        padding: 1.5rem 2rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        border: 1px solid rgba(128,128,128,0.25);
    }

    .yubi-title {
        font-size: 2.2rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }

    .yubi-subtitle {
        font-size: 1rem;
        opacity: 0.75;
    }

    .section-title {
        font-size: 1.25rem;
        font-weight: 650;
        margin-top: 1rem;
        margin-bottom: 0.5rem;
    }

    .result-card {
        padding: 1rem;
        border-radius: 14px;
        border: 1px solid rgba(128,128,128,0.25);
        min-height: 110px;
    }

    .result-label {
        font-size: 0.85rem;
        opacity: 0.7;
        margin-bottom: 0.35rem;
    }

    .result-value {
        font-size: 1.35rem;
        font-weight: 650;
    }

    .status-pill {
        display: inline-block;
        padding: 0.3rem 0.75rem;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 650;
        border: 1px solid rgba(128,128,128,0.3);
    }

    .footer {
        text-align: center;
        opacity: 0.55;
        font-size: 0.8rem;
        margin-top: 2rem;
        padding-top: 1rem;
        border-top: 1px solid rgba(128,128,128,0.2);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# -----------------------------
# Header
# -----------------------------
st.markdown(
    """
    <div style="
        margin-top: 0.5rem;
        margin-bottom: 1.5rem;
        font-size: 1.8rem;
        font-weight: 700;
        line-height: 1.2;
    ">
        🛡️ YUBI Customer Transcript Analyzer
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# Transcript Input
# -----------------------------
st.markdown(
    '<div class="section-title">📝 Customer Transcript</div>',
    unsafe_allow_html=True,
)

transcript = st.text_area(
    "Enter customer transcript",
    placeholder=(
        "Example: My payment failed and my phone number is 9876543210."
    ),
    height=180,
    label_visibility="collapsed",
)


analyze = st.button(
    "🔍 Analyze Transcript",
    type="primary",
    use_container_width=True,
)


# -----------------------------
# Analysis
# -----------------------------
if analyze:

    if not transcript.strip():
        st.warning("Please enter a transcript.")

    else:
        try:
            with st.spinner("Analyzing transcript..."):

                response = requests.post(
                    API_URL,
                    json={"transcript": transcript},
                    timeout=10,
                )

            if response.status_code == 200:

                result = response.json()

                st.success("Transcript analyzed successfully!")

                # -----------------------------
                # Result Summary
                # -----------------------------
                st.markdown(
                    '<div class="section-title">📊 Analysis Summary</div>',
                    unsafe_allow_html=True,
                )

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.markdown(
                        f"""
                        <div class="result-card">
                            <div class="result-label">🎯 INTENT</div>
                            <div class="result-value">
                                {result["intent"].replace("_", " ").title()}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                with col2:
                    severity = result["severity"].lower()

                    st.markdown(
                        f"""
                        <div class="result-card">
                            <div class="result-label">⚠️ SEVERITY</div>
                            <div class="result-value">
                                {severity.upper()}
                            </div>
                            <div class="status-pill">
                                {severity.title()} Priority
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                with col3:
                    pii_count = len(result["pii"])

                    st.markdown(
                        f"""
                        <div class="result-card">
                            <div class="result-label">🔐 PII DETECTED</div>
                            <div class="result-value">
                                {pii_count}
                            </div>
                            <div class="status-pill">
                                {"Protected" if pii_count > 0 else "No PII Found"}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                st.write("")

                # -----------------------------
                # Redacted Transcript
                # -----------------------------
                st.markdown(
                    '<div class="section-title">🛡️ Redacted Transcript</div>',
                    unsafe_allow_html=True,
                )

                st.info(result["redacted_text"])

                # -----------------------------
                # Detected PII
                # -----------------------------
                st.markdown(
                    '<div class="section-title">🔐 Detected PII</div>',
                    unsafe_allow_html=True,
                )

                if result["pii"]:
                    st.json(result["pii"])
                else:
                    st.success("No PII detected. The transcript is clean.")

                # -----------------------------
                # Processing Details
                # -----------------------------
                with st.expander("⚙️ View Processing Details"):

                    st.markdown("**Original Text**")
                    st.code(result["original_text"])

                    st.markdown("**Cleaned Text**")
                    st.code(result["cleaned_text"])

                    st.markdown("**Processing Pipeline**")

                    st.write(
                        "Transcript → PII Detection → "
                        "Redaction → Intent Classification → "
                        "Severity Assessment"
                    )

            else:
                st.error(
                    f"API request failed: {response.status_code}"
                )

        except requests.exceptions.ConnectionError:
            st.error(
                "Could not connect to the YUBI API. "
                "Make sure FastAPI is running."
            )

        except requests.exceptions.Timeout:
            st.error(
                "The YUBI API took too long to respond. "
                "Please try again."
            )

        except Exception as e:
            st.error(f"Unexpected error: {e}")

# -----------------------------
# Benchmark & Performance
# -----------------------------
with st.expander("📊 Benchmark & Performance"):

    st.markdown(
        """
        <div class="section-title">
            ⚡ YUBI Performance Validation
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Transcripts Tested",
            "100,000",
        )

    with col2:
        st.metric(
            "Avg. Throughput",
            "24,891.13 / sec",
        )

    with col3:
        st.metric(
            "Avg. Processing Time",
            "4.0175 sec",
        )

    with col4:
        st.metric(
            "Tests Passed",
            "9 / 9",
        )

    st.markdown("#### Run-wise Performance")

    benchmark_data = {
        "Run": ["Run 1", "Run 2", "Run 3"],
        "Processing Time (sec)": [3.0004, 5.0114, 4.0407],
        "Throughput (transcripts/sec)": [
            33329.33,
            19954.42,
            24748.16,
        ],
    }

    st.dataframe(
        benchmark_data,
        use_container_width=True,
        hide_index=True,
    )

    st.caption(
        "Benchmark based on 3 local synthetic workload runs "
        "with 100,000 transcript-processing iterations."
    )

# -----------------------------
# Footer
# -----------------------------
st.markdown(
    """
    <div class="footer">
        🛡️ YUBI Customer Transcript Analyzer
        · Privacy-aware transcript intelligence
    </div>
    """,
    unsafe_allow_html=True,
)