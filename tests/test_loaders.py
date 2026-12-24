import pytest

from nexora.data.loaders import load_csv


def test_load_valid_csv():
    df = load_csv("data/raw/sample_orders.csv")

    assert df.shape == (3, 3)
    assert "order_id" in df.columns
    assert "customer_id" in df.columns
    assert "payment_value" in df.columns


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_csv("data/raw/missing.csv")


def test_invalid_file_extension():
    with pytest.raises(ValueError):
        load_csv("pyproject.toml")