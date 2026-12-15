
from __future__ import annotations

import pandas as pd


def detect_zscore_anomalies(
    df: pd.DataFrame,
    columns: list[str],
    threshold: float = 3.0,
) -> pd.DataFrame:
    """
    Detect statistical anomalies using the Z-Score method.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if not columns:
        raise ValueError("At least one column must be provided.")

    if threshold <= 0:
        raise ValueError("Threshold must be greater than zero.")

    results = []

    for column in columns:

        if column not in df.columns:
            raise ValueError(f"Column '{column}' does not exist.")

        if not pd.api.types.is_numeric_dtype(df[column]):
            raise TypeError(
                f"Column '{column}' must be numeric."
            )

        mean = df[column].mean()
        std = df[column].std()

        if pd.isna(std) or std == 0:
            continue

        z_scores = (df[column] - mean) / std

        mask = z_scores.abs() > threshold

        anomalies = df.loc[mask].copy()

        if not anomalies.empty:
            anomalies["anomaly_column"] = column
            anomalies["z_score"] = z_scores[mask]

            results.append(anomalies)

    if not results:
        return pd.DataFrame(
            columns=[
                *df.columns,
                "anomaly_column",
                "z_score",
            ]
        )

    return pd.concat(results)
