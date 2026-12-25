CREATE TABLE IF NOT EXISTS staging_sellers (seller_id VARCHAR(50) PRIMARY KEY,
    seller_zip_code_prefix INTEGER NOT NULL,seller_city VARCHAR(100) NOT NULL,seller_state VARCHAR(10) NOT NULL);