import pandas as pd
import os

def task_func(filename):
    """
    Read a CSV file of pandas, reverse the order of the lines and write the inverted lines back into the file.
    Then move the cursor back to the beginning of the file. The header should not be inverted and the file may be empty.

    Parameters:
    - filename (str): The name of the CSV file.

    Returns:
    - filename (str): The name of the CSV file.
    """
    # Check if the file exists
    if not os.path.isfile(filename):
        raise FileNotFoundError(f"The file {filename} does not exist.")

    # Read the CSV file
    try:
        df = pd.read_csv(filename)
    except pd.errors.EmptyDataError:
        # If the file is empty, return the filename as is
        return filename

    # Reverse the DataFrame rows
    df_reversed = df.iloc[::-1]

    # Write the reversed DataFrame back to the CSV file
    df_reversed.to_csv(filename, index=False)

    # Return the filename
    return filename

# Example usage:
# task_func('file.csv')