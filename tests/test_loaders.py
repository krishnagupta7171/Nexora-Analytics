
import pandas as pd
import pytest

from nexora.data.loaders import load_csv


def test_load_valid_csv(tmp_path):
    csv_file = tmp_path / "sample_orders.csv"
    csv_file.write_text(
        "order_id,customer_id,payment_value\n"
        "1001,C001,250.50\n"
        "1002,C002,450.00\n",
        encoding="utf-8",
    )

    df = load_csv(csv_file)

    assert isinstance(df, pd.DataFrame)
    assert len(df) == 2
    assert list(df.columns) == [
        "order_id",
        "customer_id",
        "payment_value",
    ]


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_csv(tmp_path / "missing.csv")


def test_invalid_file_extension(tmp_path):
    text_file = tmp_path / "sample.txt"
    text_file.write_text("sample data", encoding="utf-8")

    with pytest.raises(ValueError):
        load_csv(text_file)
