
import sqlglot
from sqlglot import exp


ALLOWED_TABLES = {"traffic_data"}


def validate_sql(sql_query):
    try:
        statements = sqlglot.parse(sql_query, read="sqlite")

        if not statements or len(statements) != 1:
            return False, "Only one SQL query is allowed."

        query = statements[0]

        if not isinstance(query, exp.Select):
            return False, "Only SELECT queries are allowed."

        tables = {
            table.name.lower()
            for table in query.find_all(exp.Table)
        }

        if not tables:
            return False, "Query must access traffic_data."

        if not tables.issubset(ALLOWED_TABLES):
            return False, "Access to unauthorized tables is not allowed."

        return True, "SQL query is valid."

    except Exception as error:
        return False, f"Invalid SQL syntax: {error}"
