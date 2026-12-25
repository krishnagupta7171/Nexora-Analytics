
import pandas as pd
import pytest

from nexora.data.profiling import profile_dataframe


def test_profile_dataframe():
    df = pd.DataFrame({
        "order_id": [1, 2, 3],
        "customer_id": ["C001", "C002", None],
        "payment_value": [250.50, 450.00, 125.75]
    })

    profile = profile_dataframe(df)

    assert profile["rows"] == 3
    assert profile["columns"] == 3
    assert profile["duplicate_rows"] == 0
    assert profile["missing_values"]["customer_id"] == 1
    assert profile["missing_percentage"]["customer_id"] == 33.33


def test_duplicate_rows():
    df = pd.DataFrame({
        "order_id": [1, 2, 2],
        "payment_value": [100, 200, 200]
    })

    profile = profile_dataframe(df)

    assert profile["duplicate_rows"] == 1


def test_empty_dataframe():
    df = pd.DataFrame()

    profile = profile_dataframe(df)

    assert profile["rows"] == 0
    assert profile["columns"] == 0
    assert profile["missing_percentage"] == {}


def test_invalid_input():
    with pytest.raises(TypeError, match="pandas DataFrame"):
        profile_dataframe([1, 2, 3])
