
import json
from agents.llm_agent import ask_llm


def create_plan(question):

    prompt = f"""
You are the planning agent of SageCopilot.

Understand the user's data science question.

Choose the required tasks:
1. query - Retrieve data using SQL.
2. analysis - Explain the results.
3. visualization - Create a chart.
4. report - Generate a report.

Return ONLY valid JSON in this format:

{{
    "intent": "analysis",
    "query": true,
    "analysis": true,
    "visualization": true,
    "report": true,
    "reason": "Short explanation"
}}

Rules:
- query must always be true.
- Set analysis true when explanation is useful.
- Set visualization true when the result can be represented as a chart.
- Set report true when a complete report is useful.
- Do not include Markdown.

USER QUESTION:
{question}
"""

    response = ask_llm(prompt)

    if response.startswith("Error:"):
        return {
            "intent": "analysis",
            "query": True,
            "analysis": True,
            "visualization": True,
            "report": True,
            "reason": "Default plan used because the LLM was unavailable."
        }

    try:

        if "```" in response:
            response = response.replace("```json", "")
            response = response.replace("```", "")

        plan = json.loads(response.strip())

        return plan

    except (json.JSONDecodeError, TypeError):

        return {
            "intent": "analysis",
            "query": True,
            "analysis": True,
            "visualization": True,
            "report": True,
            "reason": "Default plan used because the response was invalid."
        }
