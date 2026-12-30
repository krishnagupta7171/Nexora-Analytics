from nexora.config.settings import DATA_STANDARDIZED_DIR, DATA_MODELS_DIR
from nexora.data.loaders import load_csv
from nexora.models.features import build_customer_features
import pandas as pd

def load_model_source_data():
    # Load the source data for the model from standardized CSV files.

    orders = load_csv(DATA_STANDARDIZED_DIR / "orders_cleaned.csv")
    customers = load_csv(DATA_STANDARDIZED_DIR / "customers_cleaned.csv")
    order_items = load_csv(DATA_STANDARDIZED_DIR / "order_items_cleaned.csv")

    return orders, customers, order_items



def save_customer_features(observation_start: str,observation_end: str):
    # Load source data
    orders, customers, order_items = load_model_source_data()

    # Build customer features
    features = build_customer_features(orders, customers,
order_items,observation_start, observation_end)

    # Create models directory if it doesn't exist
    DATA_MODELS_DIR.mkdir(parents=True, exist_ok=True)

    # Save features
    output_path = DATA_MODELS_DIR / "customer_features.csv"
    features.to_csv(output_path, index=False)

    return features



def build_customer_target(orders,customers, observation_start: str,observation_end: str,prediction_end: str):
    # Map each order to its actual customer
    df = orders.merge(customers[["customer_id", "customer_unique_id"]],on="customer_id",how="left")

    df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])

    # Identify customers who purchased during the observation window
    observation_customers = df[(df["order_purchase_timestamp"] >= observation_start)
        & (df["order_purchase_timestamp"] < observation_end) & (df["order_status"] == "delivered")]["customer_unique_id"].unique()

    # Identify customers who purchased during the prediction window
    future_customers = df[(df["order_purchase_timestamp"] >= observation_end)
        & (df["order_purchase_timestamp"] < prediction_end) & (df["order_status"] == "delivered")]["customer_unique_id"].unique()

    # Create binary target
    target = pd.DataFrame({"customer_unique_id": observation_customers})

    target["repeat_purchase"] = (target["customer_unique_id"].isin(future_customers).astype(int))

    return target



def create_model_dataset(observation_start: str,observation_end: str,prediction_end: str):
    # Load source data
    orders, customers, order_items = load_model_source_data()

    # Build customer features
    features = build_customer_features(orders,customers,order_items,observation_start,observation_end)

    # Build target variable
    target = build_customer_target(orders,customers,observation_start,observation_end,prediction_end)

    # Combine features and target
    model_dataset = features.merge(target,on="customer_unique_id",how="inner",validate="one_to_one")

    # Save dataset
    DATA_MODELS_DIR.mkdir(parents=True, exist_ok=True)

    model_dataset.to_csv(DATA_MODELS_DIR / "customer_model_dataset.csv",index=False)

    return model_dataset