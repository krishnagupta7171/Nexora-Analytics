CREATE TABLE IF NOT EXISTS staging_products (product_id VARCHAR(50) PRIMARY KEY,product_category_name VARCHAR(100),product_name_lenght INTEGER,
    product_description_lenght INTEGER,product_photos_qty INTEGER,product_weight_g DOUBLE PRECISION,
    product_length_cm DOUBLE PRECISION,product_height_cm DOUBLE PRECISION,product_width_cm DOUBLE PRECISION);