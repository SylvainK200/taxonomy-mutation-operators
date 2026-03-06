import sqlite3
import pandas as pd

def task_func(db_file: str, query: str) -> pd.DataFrame:
    """Query an SQLite database and return the results.

    This function connects to a given SQLite database, executes a given SQL query,
    and returns the results as a pandas DataFrame.

    Parameters:
    - db_file (str): Path to the SQLite database file.
    - query (str): SQL query to execute.

    Returns:
    - pd.DataFrame: A DataFrame containing the results of the executed query.
    """
    # Connect to the SQLite database
    conn = sqlite3.connect(db_file)
    
    try:
        # Execute the query and fetch the results into a DataFrame
        df = pd.read_sql_query(query, conn)
    finally:
        # Ensure the connection is closed after the operation
        conn.close()
    
    return df