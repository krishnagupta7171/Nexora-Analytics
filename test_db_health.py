from nexora.data.db_health import check_database_connection

health = check_database_connection()

print("Database Health Report")

for key, value in health.items():
    print(f"{key}: {value}")