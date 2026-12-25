from nexora.config import settings

print("Project root:", settings.PROJECT_ROOT)
print("Database host:", settings.DB_HOST)
print("Database port:", settings.DB_PORT)
print("Database name:", settings.DB_NAME)
print("Database user:", settings.DB_USER)
print("Database password loaded:", bool(settings.DB_PASSWORD))
print("Raw data directory:", settings.DATA_RAW_DIR)
print("Processed data directory:", settings.DATA_PROCESSED_DIR)