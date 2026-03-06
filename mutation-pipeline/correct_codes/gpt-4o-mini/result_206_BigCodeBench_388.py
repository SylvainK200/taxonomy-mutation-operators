import collections
import pandas as pd

def task_func(my_tuple, path_csv_files):
    # Initialize a dictionary to store the counts for each column
    result = {column: collections.Counter() for column in my_tuple}
    
    # Iterate over each CSV file path
    for file_path in path_csv_files:
        # Read the CSV file into a DataFrame
        df = pd.read_csv(file_path)
        
        # Iterate over each column specified in the tuple
        for column in my_tuple:
            if column in df.columns:
                # Update the counter for the column with the values from the DataFrame
                result[column].update(df[column])
    
    # Convert the Counter objects to regular dictionaries for the final output
    result = {column: dict(counter) for column, counter in result.items()}
    
    return result

# Example usage with mock data
if __name__ == "__main__":
    from unittest.mock import MagicMock
    import pandas as pd
    
    # Mock data
    df1 = pd.DataFrame({'Country': ['USA', 'Canada', 'USA'], 'Gender': ['Male', 'Female', 'Male']})
    df2 = pd.DataFrame({'Country': ['UK', 'USA', 'Germany'], 'Gender': ['Male', 'Male', 'Female']})
    
    # Mock the pd.read_csv function to return the mock data
    pd.read_csv = MagicMock(side_effect=[df1, df2])
    
    # Call the function with the mock data
    result = task_func(('Country', 'Gender'), ['file1.csv', 'file2.csv'])
    
    # Print the result for the 'Country' column
    print(result['Country'])  # Output: {'USA': 3, 'Canada': 1, 'UK': 1, 'Germany': 1}