
import pandas as pd

from agents.sql_agent import generate_sql
from utils.sql_validator import validate_sql
from database.schema_manager import get_connection


MAX_ATTEMPTS = 3


def execute_query(sql_query):
    is_valid, message = validate_sql(sql_query)

    if not is_valid:
        raise ValueError(message)

    connection = get_connection()
    print("DEBUG - Connection type:", type(connection))
    print("DEBUG - Connection:", connection)

    try:
        connection.execute("PRAGMA query_only = ON")
        result = pd.read_sql_query(sql_query, connection)
        return result

    finally:
        connection.close()


def process_question(question):

    error_feedback = None
    attempts = []

    for attempt in range(1, MAX_ATTEMPTS + 1):

        print(f"Agent attempt: {attempt}")

        sql_query = generate_sql(
            question,
            error_feedback
        )

        if sql_query.startswith("Error:"):
            raise RuntimeError(sql_query)

        is_valid, message = validate_sql(sql_query)

        if not is_valid:
            error_feedback = message
            attempts.append({
                "attempt": attempt,
                "sql": sql_query,
                "status": "Validation failed",
                "error": message
            })
            continue

        try:
            result = execute_query(sql_query)

            attempts.append({
                "attempt": attempt,
                "sql": sql_query,
                "status": "Success",
                "error": None
            })

            return {
                "question": question,
                "sql": sql_query,
                "result": result,
                "attempts": attempts,
                "total_attempts": attempt
            }

        except Exception as error:

            error_feedback = str(error)

            attempts.append({
                "attempt": attempt,
                "sql": sql_query,
                "status": "Execution failed",
                "error": error_feedback
            })

    raise RuntimeError(
        f"Unable to generate a successful SQL query "
        f"after {MAX_ATTEMPTS} attempts. "
        f"Last error: {error_feedback}"
    )
