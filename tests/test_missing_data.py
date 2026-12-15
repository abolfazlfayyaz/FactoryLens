
import pandas as pd
import pytest

from factorylens import missing_data_report


def test_missing_data_report_basic():
    df = pd.DataFrame({
        "temperature": [20, None, 25, 30],
        "pressure": [100, 110, None, 120],
        "speed": [None, 50, 55, 60]
    })

    report = missing_data_report(df)

    assert report["total_rows"] == 4
    assert report["total_columns"] == 3
    assert report["total_cells"] == 12
    assert report["total_missing_count"] == 3
    assert report["total_valid_count"] == 9
    assert report["overall_missing_percentage"] == 25.0


def test_missing_data_report_without_missing_values():
    df = pd.DataFrame({
        "temperature": [20, 25, 30],
        "pressure": [100, 110, 120]
    })

    report = missing_data_report(df)

    assert report["total_missing_count"] == 0
    assert report["total_valid_count"] == 6
    assert report["overall_missing_percentage"] == 0.0


def test_missing_data_report_all_missing_values():
    df = pd.DataFrame({
        "temperature": [None, None],
        "pressure": [None, None]
    })

    report = missing_data_report(df)

    assert report["total_missing_count"] == 4
    assert report["total_valid_count"] == 0
    assert report["overall_missing_percentage"] == 100.0


def test_missing_data_report_empty_dataframe():
    df = pd.DataFrame()

    report = missing_data_report(df)

    assert report["total_rows"] == 0
    assert report["total_cells"] == 0
    assert report["overall_missing_percentage"] == 0.0


def test_missing_data_report_invalid_input():
    with pytest.raises(TypeError):
        missing_data_report([1, 2, 3])
