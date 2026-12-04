
from database.schema_manager import (
    get_tables,
    get_schema,
    get_sample_data,
    get_table_statistics,
    get_database_context
)

print("\n--- AVAILABLE TABLES ---")
print(get_tables())

print("\n--- DATABASE SCHEMA ---")
for column in get_schema():
    print(column)

print("\n--- SAMPLE DATA ---")
print(get_sample_data())

print("\n--- TABLE STATISTICS ---")
print(get_table_statistics())

print("\n--- DATABASE CONTEXT ---")
print(get_database_context())
