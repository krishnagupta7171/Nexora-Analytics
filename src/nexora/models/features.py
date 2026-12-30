import pandas as pd
from sklearn.model_selection import train_test_split


def build_customer_features(orders: pd.DataFrame, customers: pd.DataFrame, order_items: pd.DataFrame,observation_start: str,observation_end: str) -> pd.DataFrame:
    # Build customer features from historical orders and order items data.

    # Calculate total order value
    order_values = (order_items.assign(order_value=order_items["price"] + order_items["freight_value"]).groupby("order_id")
        .agg(order_value=("order_value", "sum")).reset_index())

    # Merge order values with historical orders
    df = orders.merge(customers[["customer_id", "customer_unique_id"]],  on="customer_id",how="left", validate="many_to_one").merge( order_values,on="order_id",how="left")

    df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])
    df = df[(df["order_purchase_timestamp"] >= observation_start) & (df["order_purchase_timestamp"] < observation_end)].copy()
    df = df[df["order_status"] == "delivered"].copy()

    # Aggregate customer purchasing behaviour
    features = (df.groupby("customer_unique_id").agg(total_orders=("order_id", "nunique"),total_spending=("order_value", "sum"),
            average_order_value=("order_value", "mean"),first_purchase=("order_purchase_timestamp", "min"),last_purchase=("order_purchase_timestamp", "max"),).reset_index())

    # Calculate customer purchase recency
    observation_end = pd.Timestamp(observation_end)

    features["days_since_last_purchase"] = (observation_end - features["last_purchase"]).dt.days

    # Calculate average days between purchases
    features["average_days_between_orders"] = ((features["last_purchase"] - features["first_purchase"]).dt.days / (features["total_orders"] - 1).replace(0, pd.NA))

    features["average_days_between_orders"] = (features["average_days_between_orders"].fillna(0)).astype(float)

    return features



def prepare_features_target(df: pd.DataFrame):
    # Select input features
    feature_columns = [
        "total_orders",
        "total_spending",
        "average_order_value",
        "days_since_last_purchase",
        "average_days_between_orders"
    ]

    X = df[feature_columns].copy()
    y = df["repeat_purchase"].copy()

    return X, y


def split_dataset(X: pd.DataFrame, y: pd.Series):
    X_train, X_test, y_train, y_test = train_test_split(X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y)

    return X_train, X_test, y_train, y_test