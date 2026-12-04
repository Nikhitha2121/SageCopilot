
from agents.query_agent import process_question


question = "What is the average traffic volume for each weather condition?"

print("\n--- AUTONOMOUS AGENT STARTED ---")

try:
    response = process_question(question)

    print("\n--- USER QUESTION ---")
    print(response["question"])

    print("\n--- GENERATED SQL ---")
    print(response["sql"])

    print("\n--- QUERY RESULT ---")
    print(response["result"])

    print("\n--- AGENT EXECUTION HISTORY ---")

    for attempt in response["attempts"]:
        print("\nAttempt:", attempt["attempt"])
        print("Status:", attempt["status"])
        print("SQL:", attempt["sql"])

        if attempt["error"]:
            print("Error:", attempt["error"])

    print("\nTotal Attempts:", response["total_attempts"])

except Exception as error:
    print("\nAgent Error:", error)
