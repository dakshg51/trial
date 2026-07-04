"""
insurance_api.py — Insurance Plan Data API (Mock)

Provides a mock interface simulating calls to an insurance company's API
to retrieve plan details, coverage limits, deductibles, and co-pay rules.

Responsibilities:
    - Store mock plan data for Plan A (Insurer1 — Priya primary, Aarav dependent)
      and Plan B (Insurer2 — Aarav primary, Priya dependent)
    - Expose functions to query coverage details by member ID or plan code
    - Return structured plan objects including:
        * annual deductible (INR)
        * co-insurance percentage
        * out-of-pocket maximum (INR)
        * covered procedures list
        * pre-authorization requirements
    - Simulate network latency / error responses for robustness testing

Inputs:
    - plan_id (str): plan identifier ('plan_a' or 'plan_b')
    - member_id (str): member identifier (e.g., 'priya', 'aarav')
Outputs:
    - dict: full plan details for the requested member
"""

from typing import Any
