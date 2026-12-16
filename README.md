# NoteGuard AI

### Clinical Documentation Intelligence

*Every clinical detail matters.*

An AI-powered clinical documentation auditing prototype designed to identify omissions, hallucinations, contradictions and safety-critical inconsistencies in AI-generated medical notes.

**Created by Gorja Gaba, MBBS**

[Launch Live Application](https://noteguard-ai.streamlit.app)

---

## The Problem

As generative AI becomes increasingly integrated into healthcare documentation, ensuring the accuracy and integrity of AI-generated clinical notes becomes essential.

Even seemingly minor documentation discrepancies involving allergies, medication dosages, medical history or examination findings may have significant clinical implications.

NoteGuard AI explores how an additional AI-assisted review layer could support clinical documentation quality assurance.

## Product Overview

NoteGuard AI compares an original consultation transcript with its corresponding AI-generated clinical note to identify potentially significant documentation discrepancies.

### Core Features

- AI-powered clinical documentation auditing
- Clinical omission and hallucination detection
- Medication and allergy discrepancy identification
- Severity-based classification
- Side-by-side clinical evidence comparison
- Suggested documentation corrections
- Human-in-the-loop reviewer assessment
- Automatic AI retries and model fallback
- Interactive model evaluation dashboard
- Downloadable audit reports and structured JSON outputs

## System Architecture

Consultation Transcript + Generated Clinical Note

↓

Structured Clinical Audit Prompt

↓

Gemini LLM Analysis

↓

Structured JSON Response

↓

Severity Classification and Evidence Matching

↓

Human Review and Report Generation

## AI Reliability Framework

The application incorporates automatic retries and model fallback to improve service reliability.

Configured models:

1. Gemini 3.5 Flash Lite
2. Gemini 3.1 Flash Lite
3. Gemini 3.8 Flash

The responding model is recorded in each successful audit. If all configured models fail, the application reports the failure rather than generating simulated audit results.

## Preliminary Performance Benchmark

A preliminary evaluation was conducted using five fictional clinical scenarios and Gemini 3.5 Flash Lite.

| Metric | Recorded Result |
| --- | ---: |
| Precision | 100% |
| Recall | 75% |
| F1 Score | 85.7% |
| Cases Evaluated | 5 |
| Correct Detections | 12 |
| Missed Discrepancies | 4 |
| False Positives | 0 |

### Case-Level Results

| Clinical Scenario | Detected | Missed | False Positives |
| --- | ---: | ---: | ---: |
| Respiratory | 3 | 0 | 0 |
| Medication | 2 | 1 | 0 |
| Neurological | 2 | 3 | 0 |
| Dermatology | 5 | 0 | 0 |
| Accurate Documentation | 0 | 0 | 0 |

[View Raw Evaluation Data](NoteGuard_Evaluation%202.json)

These results are preliminary, manually scored and based on a small fictional dataset. Neurological scoring remains provisional pending detailed verification.

### Key Observations

- Explicit clinical contradictions were detected across several demonstration cases.
- Clinical omissions appeared more challenging in selected scenarios.
- The accurate documentation case generated no false-positive findings.
- Further evaluation is required to assess consistency across repeated runs and larger datasets.

## Clinical Safety Framework

NoteGuard AI incorporates:

- Fictional-data confirmation before analysis
- Source quotation matching
- Transparent severity classification
- Individual reviewer assessment
- Explicit clinical limitations
- Model attribution for audit traceability

The application is designed to support exploration of clinical AI quality assurance, not replace clinical judgement.

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python | Application logic |
| Streamlit | Product interface and deployment |
| Google Gemini API | Large language model analysis |
| JSON | Structured outputs and evaluation data |
| CSS | Custom minimalist interface |
| GitHub | Version control and documentation |

## Limitations

- Evaluated on five fictional cases only.
- No independent clinical validation.
- Manual scoring may introduce reviewer bias.
- Model outputs may vary across repeated runs.
- AI may miss clinically important discrepancies.
- Evidence matching does not establish clinical correctness.
- Not intended for real patient data or clinical decision-making.

## Future Development

- Expanded clinical benchmark datasets
- Automated evaluation pipelines
- Comparative evaluation across multiple LLMs
- Improved clinical omission detection
- Longitudinal model performance tracking
- More granular clinical error classification

## About the Creator

**Gorja Gaba, MBBS**

NoteGuard AI is an independent, AI-assisted portfolio project exploring the intersection of clinical medicine, artificial intelligence, healthcare product development and responsible AI evaluation.

The project demonstrates clinical problem identification, product prototyping, structured LLM integration, clinical evaluation framework design and iterative product development.

---

**Disclaimer**

NoteGuard AI is a research and educational prototype. It is not a clinically validated medical device. Use fictional clinical information only. Inputs are processed by Google Gemini.

Copyright © 2026 Gorja Gaba.
