import sqlite3
def task_func(db_name, table_name, csv_path="data.csv"):
    # Connect to the SQLite database
    conn = sqlite3.connect(db_name)
    
    try:
        # Read the table into a pandas DataFrame
        df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
        
        # Export the DataFrame to a CSV file
        df.to_csv(csv_path, index=False)
        
        # Return the absolute path of the CSV file
        return os.path.abspath(csv_path)
    
    finally:
        # Ensure the connection is closed
        conn.close()

# Example usage:
# print(task_func('test.db', 'People'))
# print(task_func('/absolute/path/to/test.db', 'Orders', 'orders.csv'))