import pandas as pd

def validate_dataframe(df: pd.DataFrame, required_columns: list[str]) -> None:
    if df.empty:
        raise ValueError("Dataset is empty.")

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if df[required_columns].isnull().any().any():
        raise ValueError("Required columns contain missing values.")