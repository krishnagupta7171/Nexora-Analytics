from sqlalchemy import text

from nexora.data.database import get_engine


def check_database_connection():
    engine = get_engine()

    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT current_database(), version();"))

            database_name, database_version = result.fetchone()

            return {
                "status": "healthy",
                "database": database_name,
                "version": database_version,
            }

    except Exception as error:
        return {
            "status": "unhealthy",
            "error": str(error),
        }