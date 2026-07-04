"""
calculator.py — INR Out-of-Pocket Cost Calculator

Computes the exact financial breakdown of a health insurance claim after
applying COB rules, deductibles, co-insurance, and out-of-pocket maximums.

Responsibilities:
    - Accept a COB decision (from cob_engine) and plan details (from insurance_api)
    - Apply deductible: subtract remaining annual deductible from claim first
    - Apply co-insurance: calculate insurer's share vs. patient's share
    - Apply out-of-pocket maximum: cap patient liability at the OOP max
    - Combine primary and secondary insurer calculations in the correct order
    - Return an itemized breakdown in INR for each claim line

Inputs:
    - cob_result (dict): output from cob_engine with primary/secondary plan info
    - plan_a (dict): full plan A details including deductible, co-insurance, OOP max
    - plan_b (dict): full plan B details including deductible, co-insurance, OOP max
    - claim_amount_inr (float): total claimed amount in INR
Outputs:
    - dict: {claim_total, primary_pays, secondary_pays, patient_pays,
             deductible_applied, coinsurance_breakdown, oop_max_applied}
"""

from typing import Any
