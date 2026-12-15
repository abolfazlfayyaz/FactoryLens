
import pandas as pd


def missing_data_report(df: pd.DataFrame) -> dict:
    """
    Generate a report on missing data in the DataFrame.

    Parameters
    ----------
    df : pandas.DataFrame
        Input industrial dataset.

    Returns
    -------
    dict
        Missing data report.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    total_rows = len(df)
    total_columns = len(df.columns)
    total_cells = total_rows * total_columns

    missing_per_column = df.isna().sum()
    valid_per_column = total_rows - missing_per_column

    total_missing_count = int(missing_per_column.sum())
    total_valid_count = total_cells - total_missing_count

    overall_missing_percentage = (
        (total_missing_count / total_cells) * 100
        if total_cells > 0 else 0.0
    )

    missing_percentage_per_column = (
        df.isna().mean() * 100
    )

    missing_report = {
        "total_rows": total_rows,
        "total_columns": total_columns,
        "total_cells": total_cells,
        "total_missing_count": total_missing_count,
        "total_valid_count": total_valid_count,
        "overall_missing_percentage": overall_missing_percentage,
        "missing_count_per_column": missing_per_column.to_dict(),
        "valid_count_per_column": valid_per_column.to_dict(),
        "missing_percentage_per_column": (
            missing_percentage_per_column.to_dict()
        )
    }
    return missing_report
