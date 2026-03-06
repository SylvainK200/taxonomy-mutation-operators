import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

def task_func(db_name, table_name):
    # Connect to the SQLite3 database
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    # Retrieve the table schema
    cursor.execute(f"PRAGMA table_info({table_name})")
    columns_info = cursor.fetchall()
    
    # Identify numerical columns, excluding 'id'
    numerical_columns = []
    for col in columns_info:
        col_name = col[1]
        col_type = col[2].upper()
        if col_name.lower() != 'id' and col_type in ('INTEGER', 'REAL', 'FLOAT', 'NUMERIC'):
            numerical_columns.append(col_name)
    
    # Check if there are at least two numerical columns
    if len(numerical_columns) < 2:
        raise ValueError("The table must have at least two numerical columns.")
    
    # Load data into a DataFrame
    df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
    
    # Close the database connection
    conn.close()
    
    # Plot the relationship between the first and second numerical columns
    x_col = numerical_columns[0]
    y_col = numerical_columns[1]
    
    ax = df.plot.scatter(x=x_col, y=y_col)
    ax.set_xlabel(x_col)
    ax.set_ylabel(y_col)
    
    return ax

# Example usage:
# ax = task_func('/path/to/database/test.db', 'People')
# plt.show()