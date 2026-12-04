
from database.schema_manager import get_table_statistics

stats = get_table_statistics()

print("Dashboard Statistics:")
print(stats)
