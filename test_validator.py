
from utils.sql_validator import validate_sql

queries = [
    "SELECT AVG(traffic_volume) FROM traffic_data",
    "DELETE FROM traffic_data",
    "SELECT * FROM users",
    "DROP TABLE traffic_data"
]

for query in queries:
    valid, message = validate_sql(query)

    print("\nQuery:", query)
    print("Valid:", valid)
    print("Message:", message)
