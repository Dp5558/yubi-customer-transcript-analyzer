\# YUBI Customer Transcript Analyzer



\## 1. Problem



A customer-service transcript processing pipeline that:



\- Cleans customer transcripts

\- Detects Personally Identifiable Information (PII)

\- Redacts detected PII

\- Identifies customer intent

\- Classifies issue severity

\- Validates input safety through invariants

\- Rejects invalid or unsafe inputs

\- Provides automated tests for normal and adversarial cases



\## 2. Architecture



```text

Customer Transcript

&#x20;       |

&#x20;       v

Invariant Validation

&#x20;       |

&#x20;       +---- Invalid --> Reject

&#x20;       |

&#x20;       v

Transcript Cleaning

&#x20;       |

&#x20;       v

PII Detection

&#x20;       |

&#x20;       v

PII Redaction

&#x20;       |

&#x20;       v

Intent Detection

&#x20;       |

&#x20;       v

Severity Detection

&#x20;       |

&#x20;       v

Structured Result

```



\## 3. Safety and Invariants



The pipeline validates input before processing.



Current invariants include:



1\. Input must be a string.

2\. Transcript must not be empty.

3\. Transcript must contain at least one word.

4\. Excessive spaces or tabs are rejected.

5\. Extremely large transcripts are rejected.



The maximum transcript length is currently limited to 100,000 characters.



Invalid input raises a clear `ValueError` instead of entering the processing pipeline.



\## 4. PII Protection



The system detects and redacts supported PII before downstream intent and severity analysis.



Examples include:



\- Email addresses

\- Phone numbers

\- PAN numbers



Detected values are replaced with safe placeholders such as:



```text

\[EMAIL]

\[PHONE]

\[PAN]

```



This prevents downstream components from unnecessarily processing raw sensitive values.



\## 5. Intent and Severity



The system classifies customer intent and issue severity after PII redaction.



This separation keeps the processing stages modular and makes individual components easier to test and replace.



\## 6. Testing



The project contains automated tests covering:



\- Payment failure detection

\- Account closure detection

\- High-severity fraud cases

\- Multiple PII types

\- Empty transcripts

\- Whitespace-only transcripts

\- Invalid input types

\- Excessive whitespace

\- Oversized transcripts



Current test result:



```text

9 passed

```



\## 7. Design Decisions



\### Deterministic processing



The current implementation uses deterministic processing rules so that the same transcript produces reproducible results.



\### Fail-fast validation



Invalid input is rejected before expensive or downstream processing begins.



\### Modular architecture



Detection, redaction, preprocessing, invariants, API, auditing, and dashboard components are separated into individual modules.



\### Testable pipeline



The core processing function is independent of the dashboard, allowing automated testing without requiring a UI.



\## 8. Repository Structure



```text

yubi-challenge/

├── app.py

├── data/

├── src/

│   ├── api.py

│   ├── pipeline.py

│   ├── audit/

│   ├── dashboard/

│   ├── detectors/

│   ├── generator/

│   ├── invariants/

│   └── preprocessing/

├── tests/

│   └── test\_pipeline.py

├── requirements.txt

├── pytest.ini

├── README.md

└── SUBMISSION.md

```

## 9. Reproducibility

The project is intended to run in an isolated Python virtual environment.

Automated tests can be executed with:

```bash
pytest -q
```

A Dockerfile is included for containerized deployment, but Docker execution was not performed during local verification.

## 10. Performance Evaluation

A local benchmark was performed by processing the same transcript 100,000 times across 3 independent runs.

Benchmark results:

```text
Run 1: 3.0004 seconds | 33,329.33 transcripts/second
Run 2: 5.0114 seconds | 19,954.42 transcripts/second
Run 3: 4.0407 seconds | 24,748.16 transcripts/second

Average processing time: 4.0175 seconds
Standard deviation: 1.0057 seconds
Average throughput: 24,891.13 transcripts/second
```

The benchmark was performed locally and measures repeated transcript-processing iterations, not production traffic or real customer calls. The variation between runs is reported transparently.

## 11. AI Assistance

AI engineering assistance was used during development for code review, test-case generation, documentation improvement, and architectural discussion.

All generated suggestions were reviewed, adapted, and tested against the project before inclusion.

A separate AI Assistance Audit Log will document the major AI-assisted development activities.

## 12. Final Verification

Final verification status:

- Automated tests: 9/9 passed.
- Dockerfile: included, but Docker execution was not performed locally.
- Dependencies are pinned.
- Benchmark: 100,000 transcript-processing iterations across 3 runs.
- Average throughput: 24,891.13 transcripts/second.
- Average processing time: 4.0175 seconds.
- Standard deviation: 1.0057 seconds.
- Documentation matches the final implementation.
- Repository status will be checked before submission.
- Final Git commit SHA will be recorded after the final commit.
