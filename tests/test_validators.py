import pandas as pd
import pytest

from nexora.data.validators import validate_dataframe


def test_valid_dataframe():
    df = pd.DataFrame({
        "order_id": [1, 2, 3],
        "customer_id": ["C001", "C002", "C003"]
    })

    validate_dataframe(df, ["order_id", "customer_id"])


def test_empty_dataframe():
    df = pd.DataFrame()

    with pytest.raises(ValueError, match="Dataset is empty"):
        validate_dataframe(df, ["order_id"])


def test_missing_columns():
    df = pd.DataFrame({
        "order_id": [1, 2]
    })

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_dataframe(df, ["order_id", "customer_id"])


def test_missing_values():
    df = pd.DataFrame({
        "order_id": [1, 2],
        "customer_id": ["C001", None]
    })

    with pytest.raises(ValueError, match="missing values"):
        validate_dataframe(df, ["order_id", "customer_id"])