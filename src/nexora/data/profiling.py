
import pandas as pd


def profile_dataframe(df: pd.DataFrame) -> dict:
    # Generate a profile of the DataFrame, including row and column counts, data types, missing values, duplicates, and memory usage.

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    missing_values = df.isnull().sum()

    profile = {
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "missing_values": missing_values.to_dict(),
        "missing_percentage": (
            (missing_values / len(df) * 100).round(2).to_dict()
            if len(df) > 0
            else {}
        ),
        "duplicate_rows": int(df.duplicated().sum()),
        "memory_usage_mb": round(
            df.memory_usage(deep=True).sum() / (1024 ** 2), 2
        ),
    }

    return profile
