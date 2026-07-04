"""
output_tools.py — Output Generation Tools

A collection of output generators that produce all final artifacts:
pre-authorization letters, cost flow charts, summary reports, and
audio briefings from the COB analysis results.

Responsibilities:
    - generate_preauth_letter(): render Jinja2 HTML template into a PDF
      pre-authorization letter for each insurer using WeasyPrint
    - generate_cost_chart(): use matplotlib to produce a stacked bar / pie
      chart showing the INR cost breakdown (primary, secondary, patient)
    - generate_summary_report(): render an HTML summary report with all
      claim details, COB decision, and financial breakdown
    - generate_audio_briefing(): use gTTS to convert a plain-English summary
      string into an MP3 audio file saved in outputs/
    - All outputs are written to the outputs/ directory sub-folders

Inputs (per function):
    - context dict containing all computed claim and COB data
    - output_dir (str): base path for outputs/
Outputs:
    - File paths of all generated artifacts (letters, charts, reports, audio)
"""

import os
from pathlib import Path
from typing import Any
