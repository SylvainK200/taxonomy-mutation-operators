import pandas as pd
import re
import os

def task_func(dir_path: str, pattern: str = '^EMP'):
    """
    Look for all ascendingly sorted files in a directory that start with a given pattern, 
    and return the number of files against their size. You should return a pandas DataFrame 
    with 2 columns 'File' and 'Size' which correspond to the file name and the size respectively.

    Parameters:
    - dir_path (str): The path to the directory.
    - pattern (str): The pattern to match. Default is '^EMP' (files starting with 'EMP').

    Returns:
    - pandas.DataFrame: A pandas DataFrame with file names and their sizes.
    """
    # List all files in the directory
    try:
        files = os.listdir(dir_path)
    except FileNotFoundError:
        print(f"Directory {dir_path} not found.")
        return pd.DataFrame(columns=['File', 'Size'])

    # Filter files based on the pattern
    filtered_files = [f for f in files if re.match(pattern, f)]

    # Sort the filtered files in ascending order
    filtered_files.sort()

    # Retrieve the size of each file and store in a list of tuples
    file_sizes = []
    for file in filtered_files:
        file_path = os.path.join(dir_path, file)
        if os.path.isfile(file_path):
            size = os.path.getsize(file_path)
            file_sizes.append((file, size))

    # Create a pandas DataFrame
    df = pd.DataFrame(file_sizes, columns=['File', 'Size'])

    return df