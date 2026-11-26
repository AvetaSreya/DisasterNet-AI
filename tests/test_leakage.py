"""
DisasterNet AI — Milestone 2A
Automated Data Leakage Tests

Run with: pytest tests/test_leakage.py -v

These tests enforce that no feature uses data beyond the prediction cutoff
(08:30 IST on the prediction day D). The target is flood onset on Day D+1.
"""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARQUET_PATH = ROOT / "data" / "processed" / "flood_forecasting_dataset_preliminary.parquet"

# ── Forbidden feature patterns (must never appear in the dataset) ──────────
FORBIDDEN_FEATURE_PATTERNS = [
    # Any column referencing D+1 target-day observations
    "level_D1", "level_dp1", "level_plus1", "level_next",
    "rf_D1", "rf_dp1", "rf_plus1", "rf_next",
    "_tomorrow", "_target_day", "_t_plus_1",
    # Explicit forbidden names from leakage audit
    "cwc_level_D+1",
    "imd_basin_rf_D+1_mm",
]

SAFE_LAG_SUFFIXES = [
    "_lag1", "_lag2", "_lag3", "_lag4", "_lag5",
    "_max", "_min", "_mean", "_change",
    "_3day", "_5day", "_pct_danger", "_days_above_warning",
]


@pytest.fixture
def dataset():
    """Load the preliminary dataset."""
    if not PARQUET_PATH.exists():
        pytest.skip(f"Preliminary dataset not found: {PARQUET_PATH}")
    return pd.read_parquet(PARQUET_PATH)


class TestForbiddenColumns:
    """Verify forbidden future-data columns are absent from the dataset."""

    def test_no_forbidden_column_names(self, dataset):
        """Dataset must contain none of the forbidden column patterns."""
        cols_lower = [c.lower() for c in dataset.columns]
        violations = []
        for pattern in FORBIDDEN_FEATURE_PATTERNS:
            for col in cols_lower:
                if pattern.lower() in col:
                    violations.append((col, pattern))
        assert not violations, (
            f"Forbidden future-data columns detected: {violations}"
        )

    def test_no_plus1_in_column_names(self, dataset):
        """Column names must not reference day D+1."""
        violations = [c for c in dataset.columns
                      if "plus1" in c.lower() or "dp1" in c.lower()
                      or "d+1" in c.lower() or "next_day_rf" in c.lower()
                      or "tomorrow" in c.lower()]
        assert not violations, (
            f"Columns referencing D+1 (future) data: {violations}"
        )


class TestTemporalIntegrity:
    """Verify that feature computation only uses data up to Day D."""

    def test_lag_columns_use_past_data(self, dataset):
        """Lag columns (lag1..lag5) must reference past days, not future."""
        # Verify that lag columns shift backward (higher lag = older)
        # This is a structural/naming check; actual value check requires raw data
        lag_cols = [c for c in dataset.columns if "_lag" in c.lower()]
        for col in lag_cols:
            # Extract lag number
            import re
            match = re.search(r"lag(\d+)", col.lower())
            if match:
                lag_n = int(match.group(1))
                assert lag_n >= 1, (
                    f"Lag column {col} has lag {lag_n} < 1; this would be a future reference"
                )

    def test_no_negative_lag(self, dataset):
        """No lag-0 or negative-lag features (which would be same-day or future)."""
        import re
        lag_cols = [c for c in dataset.columns if "_lag" in c.lower()]
        future_lags = []
        for col in lag_cols:
            match = re.search(r"lag(-?\d+)", col.lower())
            if match:
                lag_n = int(match.group(1))
                if lag_n <= 0:
                    future_lags.append((col, lag_n))
        assert not future_lags, (
            f"Found zero or negative lag features (future data): {future_lags}"
        )

    def test_target_label_not_a_feature(self, dataset):
        """The flood_onset_label (D+1 outcome) must not appear as a feature."""
        # It may appear as the label column, but should not be used in features
        # Check that it is the ONLY label-related column
        label_cols = [c for c in dataset.columns if "flood_onset" in c.lower()]
        assert "flood_onset_label" in dataset.columns, "Label column missing"
        # Ensure label is not duplicated as a feature with a different name
        forbidden_label_aliases = [
            c for c in label_cols
            if c not in ["flood_onset_label", "label_confidence", "label_note"]
        ]
        assert not forbidden_label_aliases, (
            f"Label column duplicated as feature: {forbidden_label_aliases}"
        )


class TestDataIntegrity:
    """General data integrity checks."""

    def test_date_column_exists(self, dataset):
        assert "date" in dataset.columns, "Missing 'date' column"

    def test_dates_are_datetime(self, dataset):
        assert pd.api.types.is_datetime64_any_dtype(dataset["date"]), (
            "'date' column is not datetime"
        )

    def test_no_future_dates(self, dataset):
        """Dataset should not contain dates beyond today."""
        max_date = dataset["date"].max()
        today = pd.Timestamp.now().normalize()
        assert max_date <= today, (
            f"Dataset contains future dates: max date = {max_date}"
        )

    def test_label_binary(self, dataset):
        """flood_onset_label must be 0 or 1 only."""
        unique_labels = set(dataset["flood_onset_label"].unique())
        assert unique_labels <= {0, 1}, (
            f"Non-binary labels found: {unique_labels}"
        )

    def test_no_negative_rainfall(self, dataset):
        """IMD rainfall features must not contain negative values."""
        rf_cols = [c for c in dataset.columns if "rf_mm" in c.lower() or "rainfall" in c.lower()]
        for col in rf_cols:
            if dataset[col].dtype in [float, "float64", "float32"]:
                neg_count = (dataset[col].dropna() < 0).sum()
                assert neg_count == 0, (
                    f"Negative rainfall values in {col}: {neg_count} rows"
                )

    def test_sample_usable_flag(self, dataset):
        """sample_usable flag must exist and be boolean."""
        assert "sample_usable" in dataset.columns, "Missing sample_usable flag"
        assert dataset["sample_usable"].dtype == bool or \
               set(dataset["sample_usable"].unique()).issubset({True, False}), (
            "sample_usable must be boolean"
        )

    def test_preliminary_dataset_has_no_usable_samples(self, dataset):
        """The PRELIMINARY dataset should have sample_usable=False for all rows
        (since CWC and IMD data are not yet downloaded)."""
        usable_count = dataset["sample_usable"].sum()
        # This test should PASS for the preliminary dataset
        # It will FAIL once real data is loaded — which is intentional (remove test then)
        if dataset["sample_usable"].dtype == bool:
            assert usable_count == 0, (
                f"Expected 0 usable samples in preliminary dataset; found {usable_count}. "
                f"If CWC/IMD data has been loaded, update this test."
            )


class TestIMDDateConvention:
    """Verify IMD date convention is handled correctly."""

    def test_imd_feature_uses_day_D_label(self, dataset):
        """The imd_basin_rf_mm feature must correspond to the prediction day D,
        not D+1. This test checks that the metadata is consistent."""
        # This is a documentation/convention test; actual data check needs raw IMD
        # We verify that the column is present and named correctly
        expected_col = "imd_basin_rf_mm"
        assert expected_col in dataset.columns, (
            f"Expected IMD rainfall column '{expected_col}' not found. "
            f"Present columns: {list(dataset.columns)}"
        )

    def test_imd_lag_columns_ordered_correctly(self, dataset):
        """IMD lag columns should be imd_basin_rf_lag1_mm ... lag5_mm
        (not lag-1 which would be future)."""
        imd_lag_cols = sorted([
            c for c in dataset.columns
            if c.startswith("imd_basin_rf_lag") and c.endswith("_mm")
        ])
        import re
        for col in imd_lag_cols:
            match = re.search(r"lag(\d+)", col)
            if match:
                lag_n = int(match.group(1))
                assert 1 <= lag_n <= 10, (
                    f"IMD lag column {col} has unexpected lag number {lag_n}"
                )
