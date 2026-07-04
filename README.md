# DuCO-Agent — AI-Powered Health Insurance COB Assistant

## Overview
DuCO-Agent is an agentic, multi-modal AI system that automates Coordination of Benefits (COB) for patients with dual health insurance coverage.

## Scenario
Priya and Aarav Sen are a married couple in Mumbai with dual health insurance:
- Plan A (Insurer1) — Priya is primary policyholder, Aarav is dependent
- Plan B (Insurer2) — Aarav is primary policyholder, Priya is dependent

## What DuCO-Agent Does
- Ingests multi-modal inputs: scanned invoices, MRI PDFs, surgeon estimates, voice queries
- Determines COB primary vs secondary insurer per patient
- Calculates exact INR out-of-pocket costs after dual coverage
- Generates pre-authorization letters for both insurers
- Produces cost flow visualization
- Delivers plain-English audio briefing

## Tech Stack
- Python 3.9+
- Vertex AI (Gemini 2.5 Flash) — LLM and agent reasoning
- pytesseract + Pillow — OCR for scanned images
- pdfplumber — PDF text extraction
- Jinja2 — letter and report generation
- matplotlib — cost flow charts
- pyttsx3 — offline audio briefing

## Project Structure
```
duco-agent-ai-assessment/
├── agents/          # Orchestrator agent and agentic loop
├── tools/           # All tool functions called by the agent
├── mock_inputs/     # Simulated medical documents
├── outputs/         # Generated letters, reports, charts, audio
├── templates/       # Jinja2 HTML templates
└── tests/           # pytest test cases
```

## Setup
See [SETUP.md](SETUP.md) for full installation instructions including Tesseract OCR and GCP Vertex AI setup.

## Running
```
python main.py
```

