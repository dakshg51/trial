"""
generate_inputs.py — Mock Input File Generator

Generates all synthetic test input files used during development and testing
so the system can run end-to-end without real patient documents.

Responsibilities:
    - Generate priya_pt_invoice.png: a fake physiotherapy invoice image for
      Priya Sen, amount ₹30,000, rendered via Pillow and saved as PNG
    - Generate aarav_mri_report.pdf: a fake MRI report PDF for Aarav Sen
      describing ACL tear findings, created with fpdf2
    - Generate surgeon_estimate.jpg: a fake surgeon's cost estimate image
      for Aarav's ACL reconstruction surgery (₹4,50,000), saved as JPG
    - Generate user_query.txt: a plain-text file containing the natural
      language query that kicks off the orchestrator
    - All files are saved into the mock_inputs/ directory

Inputs:
    - None (standalone script, run directly)
Outputs:
    - mock_inputs/priya_pt_invoice.png
    - mock_inputs/aarav_mri_report.pdf
    - mock_inputs/surgeon_estimate.jpg
    - mock_inputs/user_query.txt
"""

import os
from pathlib import Path
from typing import Any
