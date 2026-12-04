
from agents.llm_agent import ask_llm

question = "What is an autonomous AI agent? Explain in simple words."

answer = ask_llm(question)

print("\n--- LLM RESPONSE ---")
print(answer)

