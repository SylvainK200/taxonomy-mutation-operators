import re
import os
from pathlib import Path
import glob

def task_func(directory_path: str, regex_pattern: str = r'\\(.+?\\)|\\w') -> dict:
    """
    Extracts matches from all text files in a specified directory based on a regular expression pattern. 
    It captures whatever is between parentheses as a single match, and any character outside the parentheses 
    as individual matches in the string.

    Parameters:
    - directory_path (str): The path to the directory containing the text files.
    - regex_pattern (str): The regular expression pattern to use for matching. Defaults to REGEX_PATTERN.

    Returns:
    - dict: A dictionary where keys are file names (without path) and values are lists of matches extracted from the files.
    """
    # Initialize an empty dictionary to store the results
    matches_dict = {}

    # Use pathlib to ensure the directory path is correct
    directory = Path(directory_path)

    # Check if the directory exists
    if not directory.is_dir():
        raise ValueError(f"The provided path '{directory_path}' is not a valid directory.")

    # Use glob to find all text files in the directory
    text_files = glob.glob(str(directory / '*.txt'))

    # Compile the regular expression pattern
    pattern = re.compile(regex_pattern)

    # Iterate over each text file
    for file_path in text_files:
        # Extract the file name from the path
        file_name = os.path.basename(file_path)

        # Open and read the content of the file
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()

        # Find all matches in the file content
        matches = pattern.findall(content)

        # Store the matches in the dictionary with the file name as the key
        matches_dict[file_name] = matches

    return matches_dict

# Example usage:
# matches = task_func('/path/to/directory')
# print(matches)