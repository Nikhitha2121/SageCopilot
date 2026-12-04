
import sqlite3
from pathlib import Path
import pandas as pd

# Locate the database in the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "traffic.db"


def get_connection():
    """Create a read-only database connection."""

    if not DB_PATH.exists():
        raise FileNotFoundError(
            "traffic.db not found in the project folder."
        )

    connection = sqlite3.connect(
        "file:" + DB_PATH.as_posix() + "?mode=ro",
        uri=True
    )
    connection.execute("PRAGMA query_only = ON")
    return connection


def get_tables():
    """Get all available database tables."""

    with get_connection() as conn:
        result = pd.read_sql_query(
            """
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            """,
            conn
        )

    return result["name"].tolist()


def get_schema(table_name="traffic_data"):
    """Get column names and data types."""

    with get_connection() as conn:
        cursor = conn.execute(
            f'PRAGMA table_info("{table_name}")'
        )

        columns = cursor.fetchall()

    if not columns:
        raise ValueError(
            "Table not found: " + table_name
        )

    schema = []

    for column in columns:
        schema.append({
            "column": column[1],
            "data_type": column[2],
            "not_null": bool(column[3]),
            "primary_key": bool(column[5])
        })

    return schema


def get_sample_data(table_name="traffic_data", limit=5):
    """Retrieve sample records from the table."""

    allowed_tables = get_tables()

    if table_name not in allowed_tables:
        raise ValueError("Invalid table name")

    limit = max(1, min(int(limit), 20))

    with get_connection() as conn:
        query = (
            f'SELECT * FROM "{table_name}" '
            f'LIMIT {limit}'
        )

        return pd.read_sql_query(query, conn)





def get_table_statistics(connection=None):

    close_connection = False

    # If no connection is provided, or a database path is provided,
    # use the configured read-only database connection.
    if not isinstance(connection, sqlite3.Connection):
        connection = get_connection()
        close_connection = True

    try:
        query = """
        SELECT
            COUNT(*) AS total_records,
            AVG(traffic_volume) AS average_traffic,
            MAX(traffic_volume) AS maximum_traffic,
            MIN(traffic_volume) AS minimum_traffic
        FROM traffic_data
        """

        cursor = connection.cursor()
        cursor.execute(query)

        row = cursor.fetchone()

        return {
            "total_records": row[0],
            "average_traffic": row[1],
            "maximum_traffic": row[2],
            "minimum_traffic": row[3]
        }

    finally:
        if close_connection:
            connection.close()


def get_database_context():
    """Collect database information for the AI agent."""

    tables = get_tables()

    context = []

    for table in tables:
        schema = get_schema(table)
        statistics = get_table_statistics(table)

        table_info = {
            "table_name": table,
            "columns": schema,
            "statistics": statistics,
            "sample_data": get_sample_data(table).to_dict(
                orient="records"
            )
        }

        context.append(table_info)

    return context
