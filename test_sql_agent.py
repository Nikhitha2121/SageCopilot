
from agents.sql_agent import generate_sql

question = "What is the average traffic volume?"

sql_query = generate_sql(question)

print("\n--- USER QUESTION ---")
print(question)

print("\n--- GENERATED SQL ---")
print(sql_query)
