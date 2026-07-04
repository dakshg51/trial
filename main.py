"""
main.py — DuCO-Agent Main Entry Point

This is the top-level runner for DuCO-Agent (Dual Coverage Orchestrator Agent),
an agentic AI system for health insurance Coordination of Benefits (COB).

What this file does:
    - Loads environment variables from .env (GCP project, credentials)
    - Reads the user query from mock_inputs/user_query.txt
    - Builds an input manifest pointing to all mock input files
    - Instantiates and invokes the Orchestrator from agents/orchestrator.py
    - Prints a summary of all generated output artifacts to the console

Usage:
    python main.py

Outputs:
    - Pre-authorization letters (outputs/letters/)
    - COB summary report     (outputs/reports/)
    - Cost flow chart        (outputs/visuals/)
    - Audio briefing MP3     (outputs/reports/)
"""

import os
from dotenv import load_dotenv


def main() -> None:
    """
    Entry point for DuCO-Agent.

    Loads configuration, wires up inputs, and delegates to the Orchestrator.
    All outputs are written to the outputs/ directory.
    """
    load_dotenv()
    print("DuCO-Agent starting...")


if __name__ == "__main__":
    main()
