
from agents.query_agent import process_question
from agents.analysis_agent import analyze_result

question = "What is the average traffic volume?"

response = process_question(question)

analysis = analyze_result(
    response["question"],
    response["sql"],
    response["result"]
)

print("\n--- DATABASE RESULT ---")
print(response["result"])

print("\n--- AI DATA ANALYSIS ---")
print(analysis)
