import pandas as pd


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    # Clean the column names of a DataFrame by stripping whitespace, converting to lowercase, and replacing spaces with underscores.

    cleaned_df = df.copy()

    cleaned_df.columns = (cleaned_df.columns.str.strip().str.lower().str.replace(" ", "_"))

    return cleaned_df



def convert_to_datetime(df: pd.DataFrame,columns: list[str]) -> pd.DataFrame:
    # Convert specified columns of a DataFrame to datetime format, coercing errors to NaT.
    cleaned_df = df.copy()

    for column in columns:
        if column not in cleaned_df.columns:
            raise ValueError(f"Column not found: {column}")

        cleaned_df[column] = pd.to_datetime(cleaned_df[column], errors="coerce")

    return cleaned_df