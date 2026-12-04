
from agents.planner_agent import create_plan

question = "What is the average traffic volume for each weather condition?"

plan = create_plan(question)

print("\n--- SAGECOPILOT EXECUTION PLAN ---")

for key, value in plan.items():
    print(key, ":", value)
