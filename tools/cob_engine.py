"""
cob_engine.py — Coordination of Benefits (COB) Rules Engine

Implements standard COB rules to determine which insurance plan pays first
(primary) and which pays second (secondary) for dual-coverage members.

Responsibilities:
    - Apply the Birthday Rule: the plan of the insured whose birthday falls
      earlier in the calendar year is primary
    - Apply Employment Rule: the plan under which the patient is the named
      primary policyholder (not a dependent) takes precedence
    - Handle edge cases: same birthday, Medicare/Medicaid coordination,
      active vs. dependent coverage
    - Accept two plan objects and a patient profile, return a COB decision
    - Compute how much Plan A pays, how much Plan B pays, and what remains

Inputs:
    - plan_a (dict): details of the first insurance plan
    - plan_b (dict): details of the second insurance plan
    - patient (dict): patient profile including name, DOB, relationship to each plan
    - claim_amount_inr (float): total claimed amount in INR
Outputs:
    - dict: {primary_plan, secondary_plan, primary_pays_inr,
             secondary_pays_inr, patient_owes_inr, cob_rule_applied}
"""

from typing import Any
