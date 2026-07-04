"""
orchestrator.py — DuCO-Agent Orchestrator

This module is the central brain of the DuCO-Agent system. It coordinates
all sub-agents and tools in the correct sequence to process a Coordination
of Benefits (COB) claim end-to-end.

Responsibilities:
    - Accept multi-modal inputs (images, PDFs, text queries)
    - Route inputs to the appropriate parsing tools (vision_parser, pdf_parser)
    - Query the insurance API mock for plan details
    - Invoke the COB engine to determine primary vs. secondary payer
    - Trigger pre-authorization checks for each insurer
    - Call the calculator to derive exact INR out-of-pocket amounts
    - Dispatch output_tools to generate letters, charts, reports, and audio
    - Return a structured final response to main.py

Inputs:
    - config dict containing file paths and patient details
Outputs:
    - Populated outputs/ directory with all generated artifacts
"""

import os
