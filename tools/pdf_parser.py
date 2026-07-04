"""
pdf_parser.py — PDF Document Parser

Handles extraction of text and structured data from PDF-based inputs
such as MRI reports, hospital discharge summaries, and policy documents.

Responsibilities:
    - Accept PDF file paths
    - Use pdfplumber to extract text page-by-page from PDFs
    - Clean and normalize extracted text (strip headers, whitespace)
    - Optionally pass extracted text to Gemini (via Vertex AI) for
      structured field extraction (procedure codes, amounts, dates)
    - Return a structured dict with extracted fields

Inputs:
    - pdf_path (str): absolute path to the PDF file
Outputs:
    - dict: {patient_name, date, procedure, diagnosis, amount_inr,
             provider, raw_text}
"""

import os
from pathlib import Path
from typing import Any
