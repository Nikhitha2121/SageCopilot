
from agents.query_agent import process_question
from agents.visualization_agent import create_visualization

question = "What is the average traffic volume for each weather condition?"

response = process_question(question)

fig, chart_type = create_visualization(response["result"])

print("\n--- GENERATED SQL ---")
print(response["sql"])

print("\n--- QUERY RESULT ---")
print(response["result"])

print("\n--- VISUALIZATION TYPE ---")
print(chart_type)

if fig is not None:
    fig.show()
