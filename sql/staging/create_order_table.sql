CREATE TABLE IF NOT EXISTS staging_orders (order_id VARCHAR(50) PRIMARY KEY,customer_id VARCHAR(50) NOT NULL,order_status VARCHAR(30),order_purchase_timestamp TIMESTAMP, order_approved_at TIMESTAMP,
    order_delivered_carrier_date TIMESTAMP,
    order_delivered_customer_date TIMESTAMP,
    order_estimated_delivery_date TIMESTAMP,
    actual_delivery_days DOUBLE PRECISION,
    estimated_delivery_days DOUBLE PRECISION,
    delivery_delay_days DOUBLE PRECISION,
    is_late_delivery BOOLEAN
);