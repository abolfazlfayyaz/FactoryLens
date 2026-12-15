
import pandas as pd
import pytest

from factorylens import (
    detect_zscore_anomalies,
    profile_data,
    validate_ranges,
)


def test_profile_data():
    df = pd.DataFrame(
        {
            "temperature": [25.5, 26.1, None, 25.8],
            "pressure": [100, 102, 101, 100],
        }
    )

    report = profile_data(df)

    assert report["row_count"] == 4
    assert report["column_count"] == 2
    assert report["missing_values"]["temperature"] == 1
    assert report["duplicate_rows"] == 0


def test_profile_data_rejects_empty_dataframe():
    with pytest.raises(ValueError):
        profile_data(pd.DataFrame())


def test_profile_data_rejects_non_dataframe():
    with pytest.raises(TypeError):
        profile_data([1, 2, 3])


def test_profile_data_counts_duplicate_rows():
    df = pd.DataFrame(
        {
            "temperature": [25, 25, 30],
        }
    )

    result = profile_data(df)

    assert result["duplicate_rows"] == 1


def test_validate_ranges():
    df = pd.DataFrame(
        {
            "temperature": [25, 120, 30],
        }
    )

    result = validate_ranges(
        df,
        {"temperature": (0, 100)},
    )

    assert len(result) == 1
    assert result.iloc[0]["temperature"] == 120


def test_validate_ranges_rejects_missing_column():
    df = pd.DataFrame(
        {
            "temperature": [25, 30],
        }
    )

    with pytest.raises(ValueError):
        validate_ranges(
            df,
            {"pressure": (0, 100)},
        )


def test_validate_ranges_rejects_reversed_limits():
    df = pd.DataFrame(
        {
            "temperature": [25, 30],
        }
    )

    with pytest.raises(ValueError):
        validate_ranges(
            df,
            {"temperature": (100, 0)},
        )


def test_validate_ranges_returns_empty_result_when_valid():
    df = pd.DataFrame(
        {
            "temperature": [25, 30, 40],
        }
    )

    result = validate_ranges(
        df,
        {"temperature": (0, 100)},
    )

    assert result.empty
    assert "violation_column" in result.columns


def test_validate_ranges_rejects_non_numeric_column():
    df = pd.DataFrame(
        {
            "machine_id": ["M01", "M02"],
        }
    )

    with pytest.raises(TypeError):
        validate_ranges(
            df,
            {"machine_id": (0, 100)},
        )


def test_validate_ranges_ignores_nan_values():
    df = pd.DataFrame(
        {
            "temperature": [25, None, 120],
        }
    )

    result = validate_ranges(
        df,
        {"temperature": (0, 100)},
    )

    assert len(result) == 1
    assert result.iloc[0]["temperature"] == 120


def test_validate_ranges_rejects_malformed_limits():
    df = pd.DataFrame(
        {
            "temperature": [25, 30],
        }
    )

    with pytest.raises(ValueError):
        validate_ranges(
            df,
            {"temperature": (0, 100, 200)},
        )


def test_validate_ranges_rejects_infinite_limits():
    df = pd.DataFrame(
        {
            "temperature": [25, 30],
        }
    )

    with pytest.raises(ValueError):
        validate_ranges(
            df,
            {"temperature": (0, float("inf"))},
        )


def test_validate_ranges_accepts_boundary_values():
    df = pd.DataFrame(
        {
            "temperature": [0, 50, 100],
        }
    )

    result = validate_ranges(
        df,
        {"temperature": (0, 100)},
    )

    assert result.empty


def test_detect_zscore_anomalies():
    df = pd.DataFrame(
        {
            "temperature": [70, 71, 72, 70, 73, 71, 72, 74, 70, 150],
        }
    )

    result = detect_zscore_anomalies(
        df,
        columns=["temperature"],
        threshold=2.0,
    )

    assert len(result) == 1
    assert result.iloc[0]["temperature"] == 150


def test_detect_zscore_anomalies_rejects_non_numeric():
    df = pd.DataFrame(
        {
            "machine_id": ["M01", "M02", "M03"],
        }
    )

    with pytest.raises(TypeError):
        detect_zscore_anomalies(
            df,
            columns=["machine_id"],
        )


def test_detect_zscore_anomalies_rejects_missing_column():
    df = pd.DataFrame(
        {
            "temperature": [20, 21, 22],
        }
    )

    with pytest.raises(ValueError):
        detect_zscore_anomalies(
            df,
            columns=["pressure"],
        )


def test_detect_zscore_anomalies_rejects_invalid_threshold():
    df = pd.DataFrame(
        {
            "temperature": [20, 21, 22],
        }
    )

    with pytest.raises(ValueError):
        detect_zscore_anomalies(
            df,
            columns=["temperature"],
            threshold=0,
        )


def test_detect_zscore_anomalies_constant_column():
    df = pd.DataFrame(
        {
            "temperature": [25, 25, 25, 25],
        }
    )

    result = detect_zscore_anomalies(
        df,
        columns=["temperature"],
    )

    assert result.empty
    assert "z_score" in result.columns
