from __future__ import annotations

import math
from numbers import Real

import pandas as pd


def validate_ranges(
    df: pd.DataFrame,
    limits: dict[str, tuple[float, float]],
) -> pd.DataFrame:
    """
    Identify numeric values outside configured operational ranges.

    NaN values are ignored. Minimum and maximum boundaries are inclusive.

    Parameters
    ----------
    df : pandas.DataFrame
        Input industrial dataset.
    limits : dict[str, tuple[float, float]]
        Mapping of numeric column names to (minimum, maximum).

    Returns
    -------
    pandas.DataFrame
        Rows containing values outside allowed ranges.
        A row may appear more than once if multiple columns violate
        their configured ranges.

    Raises
    ------
    TypeError
        If df is not a DataFrame, limits is not a dictionary,
        a column is not numeric, or a boundary is not numeric.
    ValueError
        If a column is missing, a limit is malformed,
        a boundary is not finite, or minimum exceeds maximum.
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if not isinstance(limits, dict):
        raise TypeError("Limits must be a dictionary.")

    violations = []

    for column, bounds in limits.items():
        if column not in df.columns:
            raise ValueError(f"Column '{column}' does not exist.")

        if not pd.api.types.is_numeric_dtype(df[column]):
            raise TypeError(f"Column '{column}' must be numeric.")

        if not isinstance(bounds, (tuple, list)) or len(bounds) != 2:
            raise ValueError(
                f"Limits for '{column}' must contain minimum and maximum."
            )

        minimum, maximum = bounds

        if (
            isinstance(minimum, bool)
            or not isinstance(minimum, Real)
            or isinstance(maximum, bool)
            or not isinstance(maximum, Real)
        ):
            raise TypeError(
                f"Limits for '{column}' must be numeric."
            )

        if not math.isfinite(minimum) or not math.isfinite(maximum):
            raise ValueError(
                f"Limits for '{column}' must be finite."
            )

        if minimum > maximum:
            raise ValueError(
                f"Minimum cannot exceed maximum for '{column}'."
            )

        invalid_mask = (
            (df[column] < minimum)
            | (df[column] > maximum)
        ).fillna(False)

        invalid_rows = df.loc[invalid_mask].copy()

        if not invalid_rows.empty:
            invalid_rows["violation_column"] = column
            invalid_rows["allowed_minimum"] = minimum
            invalid_rows["allowed_maximum"] = maximum
            violations.append(invalid_rows)

    output_columns = [
        *df.columns,
        "violation_column",
        "allowed_minimum",
        "allowed_maximum",
    ]

    if not violations:
        return pd.DataFrame(columns=output_columns)

    return pd.concat(violations)

