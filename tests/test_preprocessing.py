import pandas as pd
import pytest
import pytest

from nexora.data.preprocessing import clean_column_names, convert_to_datetime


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


def test_convert_to_datetime():
    df = pd.DataFrame({"order_date": ["2018-01-01", "2018-02-15"]})

    result = convert_to_datetime(df, ["order_date"])

    assert pd.api.types.is_datetime64_any_dtype(result["order_date"])


def test_convert_to_datetime_invalid_value():
    df = pd.DataFrame({    "order_date": ["2018-01-01", "invalid-date"]})

    result = convert_to_datetime(df, ["order_date"])

    assert pd.isna(result.loc[1, "order_date"])


def test_convert_to_datetime_missing_column():
    df = pd.DataFrame({"order_id": [1, 2]})

    with pytest.raises(ValueError, match="Column not found"):
        convert_to_datetime(df, ["order_date"])