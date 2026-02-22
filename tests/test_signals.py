import pytest
import polars as pl
from src.signals import signal_1_excluded_billing, signal_4_workforce_impossibility

def test_signal_1():
    # Setup synthetic data
    df = pl.DataFrame({
        "BILLING_PROVIDER_NPI_NUM": ["1", "2"],
        "CLAIM_FROM_MONTH": [pl.date(2024, 1, 1), pl.date(2024, 1, 1)],
        "EXCLDATE": [pl.date(2023, 1, 1), pl.date(2025, 1, 1)]
    })
    results = signal_1_excluded_billing(df)
    assert len(results) == 1
    assert results[0, "BILLING_PROVIDER_NPI_NUM"] == "1"

def test_signal_4():
    df = pl.DataFrame({
        "entity_type": ["organization", "organization"],
        "TOTAL_CLAIMS": [3000, 100] # 3000 / 22 / 8 approx 17 (>6)
    })
    results = signal_4_workforce_impossibility(df)
    assert len(results) == 1
    assert results[0, "TOTAL_CLAIMS"] == 3000
