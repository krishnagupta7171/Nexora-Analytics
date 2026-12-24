import pandas as pd

from nexora.data.preprocessing import clean_column_names


def test_clean_column_names():
    df = pd.DataFrame(columns=["Order ID", "Customer Name", " Payment Value "])

    cleaned_df = clean_column_names(df)

    assert list(cleaned_df.columns) == [
        "order_id",
        "customer_name",
        "payment_value"
    ]


def test_original_dataframe_unchanged():
    df = pd.DataFrame(columns=["Order ID"])

    clean_column_names(df)

    assert list(df.columns) == ["Order ID"]


def test_already_clean_column_names():
    df = pd.DataFrame(columns=["order_id", "customer_id"])

    cleaned_df = clean_column_names(df)

    assert list(cleaned_df.columns) == ["order_id", "customer_id"]