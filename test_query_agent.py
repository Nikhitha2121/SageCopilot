
from agents.query_agent import process_question

question = "What is the average traffic volume?"

response = process_question(question)

print("\n--- USER QUESTION ---")
print(response["question"])

print("\n--- GENERATED SQL ---")
print(response["sql"])

print("\n--- QUERY RESULT ---")
print(response["result"])
