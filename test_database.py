from sqlalchemy import text

from nexora.data.database import get_engine

engine = get_engine()

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT current_database();"))
        print("Database connection successful!")
        print("Connected database:", result.scalar())

except Exception as error:
    print("Database connection failed!")
    print(type(error).__name__, error)

finally:
    engine.dispose()