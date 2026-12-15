
from __future__ import annotations

import pandas as pd


def validate_ranges(
    df: pd.DataFrame,
    limits: dict[str, tuple[float, float]],
) -> pd.DataFrame:
    """
    Identify values outside configured operational ranges.

    Parameters
    ----------
    df : pandas.DataFrame
        Input industrial dataset.

    limits : dict
        Mapping of column names to (minimum, maximum).

    Returns
    -------
    pandas.DataFrame
        Rows containing values outside allowed ranges.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if not isinstance(limits, dict):
        raise TypeError("Limits must be a dictionary.")

    violations = []

    for column, (minimum, maximum) in limits.items():

        if column not in df.columns:
            raise ValueError(f"Column '{column}' does not exist.")

        if minimum > maximum:
            raise ValueError(
                f"Minimum cannot exceed maximum for '{column}'."
            )

        invalid_mask = (
            (df[column] < minimum)
            | (df[column] > maximum)
        )

        invalid_rows = df.loc[invalid_mask].copy()

        if not invalid_rows.empty:
            invalid_rows["violation_column"] = column
            invalid_rows["allowed_minimum"] = minimum
            invalid_rows["allowed_maximum"] = maximum

            violations.append(invalid_rows)

    if not violations:
        return pd.DataFrame(
            columns=[
                *df.columns,
                "violation_column",
                "allowed_minimum",
                "allowed_maximum",
            ]
        )

    return pd.concat(violations)
