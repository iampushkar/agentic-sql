import mysql.connector

from conversational.config import config


def get_connection():
    """Create a MySQL connection using values from the environment file."""
    return mysql.connector.connect(
        host=config.DB_HOST,
        port=config.DB_PORT,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        database=config.DB_NAME,
    )


def executeQuery(query: str):
    """
    Executes the SQL query and returns the response.

    Args:
        query: this is a MySQL query
        Example: SELECT * FROM test_db.charts
    Returns:
        A row or list of rows.
    """
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    return results


