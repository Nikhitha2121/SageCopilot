
import agents.query_agent as qa

original_generate_sql = qa.generate_sql

call_count = 0


def test_generate_sql(question, error_feedback=None):
    global call_count

    call_count += 1

    if call_count == 1:
        print("\nTesting with incorrect SQL...")
        return "SELECT unknown_column FROM traffic_data"

    print("\nSending error feedback to Qwen...")

    print("Error feedback:", error_feedback)

    return original_generate_sql(
        question,
        error_feedback
    )


qa.generate_sql = test_generate_sql


print("\n--- AUTONOMOUS ERROR RECOVERY TEST ---")

try:

    response = qa.process_question(
        "What is the average traffic volume?"
    )

    print("\n--- EXECUTION HISTORY ---")

    for attempt in response["attempts"]:
        print("\nAttempt:", attempt["attempt"])
        print("Status:", attempt["status"])
        print("SQL:", attempt["sql"])
        print("Error:", attempt["error"])

    print("\nTotal Attempts:", response["total_attempts"])

    print("\nFinal Result:")
    print(response["result"])

except Exception as error:

    print("\nAgent Error:", error)
