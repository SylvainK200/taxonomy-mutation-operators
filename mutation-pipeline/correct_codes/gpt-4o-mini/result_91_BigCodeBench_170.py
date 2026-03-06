def task_func(csv_url, sort_by_column="title"):
    import pandas as pd
    import requests
    from io import StringIO

    # Fetch the CSV data from the URL
    response = requests.get(csv_url)
    
    # Check if the response status code is 200
    if response.status_code != 200:
        raise Exception(f"Failed to fetch data. Status code: {response.status_code}")
    
    # Convert the CSV data into a format that can be read by pandas
    csv_data = StringIO(response.text)
    
    # Load the data into a pandas DataFrame
    df = pd.read_csv(csv_data)
    
    # Sort the DataFrame by the specified column
    sorted_df = df.sort_values(by=sort_by_column)
    
    # Return the sorted DataFrame
    return sorted_df

# Example usage:
# sorted_df = task_func("http://example.com/data.csv", sort_by_column="title")
# print(sorted_df)