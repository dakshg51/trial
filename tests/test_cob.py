"""
test_cob.py — Unit Tests for the COB Engine and Calculator

Contains pytest-based unit tests to verify the correctness of Coordination
of Benefits logic and the financial calculation module.

Test coverage planned:
    - test_birthday_rule_primary(): verify the plan of the earlier-birthday
      insured is correctly identified as primary
    - test_employment_rule_override(): verify that when patient is named
      policyholder on one plan and dependent on another, the policyholder
      plan is primary regardless of birthday
    - test_deductible_application(): verify deductibles are subtracted from
      claim before co-insurance is applied
    - test_coinsurance_split(): verify correct INR split between insurer
      and patient based on co-insurance percentage
    - test_oop_max_cap(): verify patient liability is capped at OOP maximum
    - test_secondary_payer_gap_fill(): verify secondary insurer fills the
      gap left by primary payer up to its own coverage limits
    - test_full_cob_aarav_scenario(): end-to-end test for Aarav's ₹4,50,000
      ACL surgery claim
    - test_full_cob_priya_scenario(): end-to-end test for Priya's ₹30,000
      physiotherapy claim

Inputs:
    - None (pytest collects and runs these automatically)
Outputs:
    - Pass/fail test results via pytest
"""

import pytest
