"""Moved to shared/survey_est.py (2026-11-04), when value-age-trend became its second user.

This shim keeps `from survey_est import ...` working for pisa_targets.py, hsls_targets.py and
hsls_time_targets.py, which put the repo root on sys.path before importing.
"""
from shared.survey_est import *  # noqa: F401,F403
from shared.survey_est import Z95, band_a, partial_r, pooled, rep_var, rubin, std_beta, wcorr_reps, wlogit, wz  # noqa: F401
