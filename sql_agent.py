
from agents.llm_agent import ask_llm
from database.schema_manager import get_database_context


def generate_sql(question, error_feedback=None):
    database_context = get_database_context()

    prompt = f"""
You are an expert SQLite query generation agent.

DATABASE SCHEMA:
{database_context}

TABLE:
traffic_data

AVAILABLE COLUMNS:
holiday, temp, rain_1h, snow_1h, clouds_all,
weather_main, weather_description, date_time, traffic_volume

USER QUESTION:
{question}

RULES:
1. Generate only SQLite SELECT queries.
2. Use only the traffic_data table.
3. Use only available columns.
4. Never generate INSERT, UPDATE, DELETE or DROP.
5. Return only one SQL query.
6. Do not include explanations or Markdown.

"""

    if error_feedback:
        prompt += f"""
PREVIOUS QUERY ERROR:
{error_feedback}

The previous query failed.
Correct the SQL query using this error feedback.
Generate a new corrected query.
"""

    prompt += "\nCORRECT SQL QUERY:"

    response = ask_llm(prompt)

    if response.startswith("Error:"):
        return response

    sql = response.strip()

    if sql.startswith("```"):
        sql = sql.replace("```sql", "").replace("```", "").strip()

    return sql
