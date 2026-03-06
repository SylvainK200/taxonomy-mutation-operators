import os
import pandas as pd

OUTPUT_DIR = './output'

def task_func(df, filename, output_dir=OUTPUT_DIR):
    """
    Save a Pandas DataFrame to a CSV file in a specified directory.

    This function takes a Pandas DataFrame and a filename as input and saves the DataFrame to a CSV file.
    The CSV file will be saved in the specified output directory.

    Parameters:
    - df (pandas.DataFrame): A Pandas DataFrame to be saved.
    - filename (str): The filename of the CSV file where the DataFrame will be saved.
    - output_dir (str, optional): The output directory.

    Returns:
    str: The absolute path of the saved CSV file.

    Requirements:
    - pandas
    - os

    Examples:
    >>> import pandas as pd
    >>> df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
    >>> 'data.csv' in task_func(df, 'data.csv')
    True
    """
    # Ensure the output directory exists
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Construct the full file path
    file_path = os.path.join(output_dir, filename)

    # Save the DataFrame to a CSV file
    df.to_csv(file_path, index=False)

    # Return the absolute path of the saved file
    return os.path.abspath(file_path)