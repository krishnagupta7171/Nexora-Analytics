
from pathlib import Path

import pandas as pd
from nexora.data.database import engine


def load_orders_to_postgres(file_path: str | Path) -> int:
    # Load orders from a CSV file into the staging_orders table in PostgreSQL.
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError("Orders dataset is empty.")

    # Convert timestamp columns from CSV strings to datetime.
    date_columns = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ]

    for column in date_columns:
        df[column] = pd.to_datetime(df[column], errors="coerce")

    with engine.begin() as connection:
        connection.exec_driver_sql("TRUNCATE TABLE staging_orders")

        df.to_sql(name="staging_orders",con=connection,if_exists="append",index=False,chunksize=500, method=None,)

    return len(df)


def load_customers_to_postgres(file_path: str | Path) -> int:
    # Load customers from a CSV file into the staging_customers table in PostgreSQL.
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError("Customers dataset is empty.")

    required_columns = [
        "customer_id",
        "customer_unique_id",
        "customer_zip_code_prefix",
        "customer_city",
        "customer_state",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if df[required_columns].isnull().any().any():
        raise ValueError("Customers dataset contains missing values.")

    with engine.begin() as connection:
        connection.exec_driver_sql("TRUNCATE TABLE staging_customers")

        df.to_sql(name="staging_customers",con=connection,
            if_exists="append",index=False,chunksize=500,method=None,)

    return len(df)


def load_order_items_to_postgres(file_path: str | Path) -> int:
    # Load order items from a CSV file into the staging_order_items table in PostgreSQL.
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError("Order Items dataset is empty.")

    required_columns = [
        "order_id",
        "order_item_id",
        "product_id",
        "seller_id",
        "shipping_limit_date",
        "price",
        "freight_value",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if df[required_columns].isnull().any().any():
        raise ValueError("Order Items dataset contains missing values.")

    df["shipping_limit_date"] = pd.to_datetime(df["shipping_limit_date"],errors="coerce")

    if df["shipping_limit_date"].isnull().any():
        raise ValueError("Invalid shipping_limit_date values found.")

    with engine.begin() as connection:
        connection.exec_driver_sql("TRUNCATE TABLE staging_order_items")

        df.to_sql(name="staging_order_items",con=connection,if_exists="append",index=False,chunksize=500,method=None,)

    return len(df)


def load_payments_to_postgres(file_path: str | Path) -> int:
    # Load payments from a CSV file into the staging_payments table in PostgreSQL.
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError("Payments dataset is empty.")

    required_columns = [
        "order_id",
        "payment_sequential",
        "payment_type",
        "payment_installments",
        "payment_value",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if df[required_columns].isnull().any().any():
        raise ValueError("Payments dataset contains missing values.")

    with engine.begin() as connection:
        connection.exec_driver_sql("TRUNCATE TABLE staging_payments")

        df.to_sql(name="staging_payments",con=connection,if_exists="append",index=False,chunksize=500,method=None,)

    return len(df)


def load_reviews_to_postgres(file_path: str | Path) -> int:
    # Load reviews from a CSV file into the staging_reviews table in PostgreSQL.
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError("Reviews dataset is empty.")

    required_columns = [
        "review_id",
        "order_id",
        "review_score",
        "review_comment_title",
        "review_comment_message",
        "review_creation_date",
        "review_answer_timestamp",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    # Only identifiers and review scores are mandatory.
    mandatory_columns = ["review_id", "order_id", "review_score"]

    if df[mandatory_columns].isnull().any().any():
        raise ValueError("Reviews dataset contains missing mandatory values.")

    # Validate review scores.
    if not df["review_score"].between(1, 5).all():
        raise ValueError("Review scores must be between 1 and 5.")

    # Convert timestamps.
    date_columns = [
        "review_creation_date",
        "review_answer_timestamp",
    ]

    for column in date_columns:
        df[column] = pd.to_datetime(df[column], errors="coerce")

        if df[column].isnull().any():
            raise ValueError(f"Invalid or missing timestamps in {column}.")

    with engine.begin() as connection:
        connection.exec_driver_sql("TRUNCATE TABLE staging_reviews")

        df.to_sql(name="staging_reviews",con=connection,if_exists="append",index=False,chunksize=500,method=None,)

    return len(df)



def load_products_to_postgres(file_path: str | Path) -> int:
    # Load products from a CSV file into the staging_products table in PostgreSQL.

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError("Products dataset is empty.")

    required_columns = [
        "product_id",
        "product_category_name",
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if df["product_id"].isnull().any():
        raise ValueError("Product IDs cannot be missing.")

    if df["product_id"].duplicated().any():
        raise ValueError("Duplicate product IDs found.")

    integer_columns = [
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
    ]

    for column in integer_columns:
        df[column] = df[column].astype("Int64")

    with engine.begin() as connection:
        connection.exec_driver_sql("TRUNCATE TABLE staging_products")

        df.to_sql(name="staging_products",con=connection,if_exists="append",index=False,chunksize=500,method=None,)

    return len(df)


def load_sellers_to_postgres(file_path: str | Path) -> int:
    # Load sellers from a CSV file into the staging_sellers table in PostgreSQL.

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError("Sellers dataset is empty.")

    required_columns = [
        "seller_id",
        "seller_zip_code_prefix",
        "seller_city",
        "seller_state",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if df[required_columns].isnull().any().any():
        raise ValueError("Sellers dataset contains missing values.")

    if df["seller_id"].duplicated().any():
        raise ValueError("Duplicate seller IDs found.")

    with engine.begin() as connection:
        connection.exec_driver_sql("TRUNCATE TABLE staging_sellers")

        df.to_sql(name="staging_sellers",con=connection,if_exists="append", index=False,chunksize=500,method=None,)

    return len(df)



def load_geolocation_to_postgres(file_path: str | Path) -> int:
    # Load geolocation data from a CSV file into the staging_geolocation table in PostgreSQL.

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError("Geolocation dataset is empty.")

    required_columns = [
        "geolocation_zip_code_prefix",
        "geolocation_lat",
        "geolocation_lng",
        "geolocation_city",
        "geolocation_state",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if df[required_columns].isnull().any().any():
        raise ValueError("Geolocation dataset contains missing values.")

    with engine.begin() as connection:
        connection.exec_driver_sql("TRUNCATE TABLE staging_geolocation RESTART IDENTITY")

        df.to_sql(name="staging_geolocation",con=connection,if_exists="append",index=False,chunksize=10000, method=None,)

    return len(df)



def load_category_translation_to_postgres(file_path: str | Path) -> int:
    # Load category translation data from a CSV file into the staging_category_translation table in PostgreSQL.

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError("Category translation dataset is empty.")

    required_columns = [
        "product_category_name",
        "product_category_name_english",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if df[required_columns].isnull().any().any():
        raise ValueError("Category translation contains missing values.")

    if df["product_category_name"].duplicated().any():
        raise ValueError("Duplicate product category names found.")

    with engine.begin() as connection:
        connection.exec_driver_sql("TRUNCATE TABLE staging_category_translation")

        df.to_sql(name="staging_category_translation",con=connection,if_exists="append",index=False, chunksize=500,method=None,)

    return len(df)
