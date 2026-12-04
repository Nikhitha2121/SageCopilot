
from agents.query_agent import process_question
from agents.analysis_agent import analyze_result
from agents.report_agent import generate_report

question = "What is the average traffic volume?"

response = process_question(question)

analysis = analyze_result(
    response["question"],
    response["sql"],
    response["result"]
)

report = generate_report(
    response["question"],
    response["sql"],
    response["result"],
    analysis
)

print(report)

with open("sagecopilot_report.md", "w", encoding="utf-8") as file:
    file.write(report)

print("\nReport saved successfully!")
