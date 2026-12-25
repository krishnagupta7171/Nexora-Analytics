CREATE TABLE IF NOT EXISTS staging_reviews (review_id VARCHAR(50) NOT NULL,order_id VARCHAR(50) NOT NULL,
    review_score INTEGER NOT NULL CHECK (review_score BETWEEN 1 AND 5),review_comment_title TEXT,review_comment_message TEXT,
    review_creation_date TIMESTAMP NOT NULL,review_answer_timestamp TIMESTAMP NOT NULL,PRIMARY KEY (review_id, order_id));