from __future__ import annotations

import pandas as pd


def profile_data(df: pd.DataFrame) -> dict:
    """
    Generate a basic data quality report.

    Parameters
    ----------
    df : pandas.DataFrame
        Input industrial dataset.

    Returns
    -------
    dict
        Data quality report.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Input DataFrame is empty.")

    report = {
        "row_count": len(df),
        "column_count": len(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
        "column_types": df.dtypes.astype(str).to_dict(),
        "memory_usage_bytes": int(
            df.memory_usage(deep=True).sum()
        ),
    }

    return report