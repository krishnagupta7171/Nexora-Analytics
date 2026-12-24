
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

load_dotenv()

db_url = URL.create(drivername="postgresql+psycopg",username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),database=os.getenv("DB_NAME"),)

engine = create_engine(db_url, pool_pre_ping=True)

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print("Database connection successful!")
        print(result.scalar())

except Exception as error:
    print("Database connection failed!")
    print(type(error).__name__, error)

finally:
    engine.dispose()
