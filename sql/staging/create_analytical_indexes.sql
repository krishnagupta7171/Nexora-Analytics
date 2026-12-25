
CREATE INDEX IF NOT EXISTS idx_orders_customer_id
ON staging_orders(customer_id);


CREATE INDEX IF NOT EXISTS idx_customers_unique_id
ON staging_customers(customer_unique_id);

CREATE INDEX IF NOT EXISTS idx_order_items_product_id
ON staging_order_items(product_id);

CREATE INDEX IF NOT EXISTS idx_order_items_seller_id
ON staging_order_items(seller_id);

CREATE INDEX IF NOT EXISTS idx_reviews_order_id
ON staging_reviews(order_id);

CREATE INDEX IF NOT EXISTS idx_products_category
ON staging_products(product_category_name);

CREATE INDEX IF NOT EXISTS idx_sellers_zip_code
ON staging_sellers(seller_zip_code_prefix);


CREATE INDEX IF NOT EXISTS idx_geolocation_zip_code
ON staging_geolocation(geolocation_zip_code_prefix);
