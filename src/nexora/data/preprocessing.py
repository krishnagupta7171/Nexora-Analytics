import pandas as pd


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    # Clean the column names of a DataFrame by stripping whitespace, converting to lowercase, and replacing spaces with underscores.

    cleaned_df = df.copy()

    cleaned_df.columns = (cleaned_df.columns.str.strip().str.lower().str.replace(" ", "_"))

    return cleaned_df