
from agents.llm_agent import ask_llm


def analyze_result(question, sql_query, result):
    if result.empty:
        return "No records were found for this question."

    result_data = result.head(20).to_string(index=False)

    prompt = f"""
You are a data analysis assistant.

USER QUESTION:
{question}

SQL QUERY:
{sql_query}

ACTUAL DATABASE RESULT:
{result_data}

TASK:
1. Explain what the result tells us.
2. Highlight important values.
3. Use simple English.
4. Do not invent numbers or facts.
5. Do not assume information that is not present in the result.
6. Keep the explanation short and clear.

ANALYSIS:
"""

    response = ask_llm(prompt)

    return response


