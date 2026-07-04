"""
vision_parser.py — Image & Vision Input Parser

Handles extraction of text and structured data from image-based inputs
such as scanned invoices, MRI report images, and surgeon estimate photos.

Responsibilities:
    - Accept image file paths (PNG, JPG, JPEG)
    - Use pytesseract (OCR) to extract raw text from images
    - Use Pillow for image pre-processing (grayscale, contrast enhancement)
      to improve OCR accuracy before passing to tesseract
    - Optionally send image to Gemini Vision (via Vertex AI) for
      structured field extraction (patient name, amounts, dates, diagnosis)
    - Return a structured dict with extracted fields

Inputs:
    - image_path (str): absolute path to the image file
Outputs:
    - dict: {patient_name, date, diagnosis, amount_inr, insurer, raw_text}
"""

import os
from pathlib import Path
from typing import Any
