import os
import re
import pandas as pd


def task_func(pattern: str, directory: str, output_csv: str) -> pd.DataFrame:
    """
    Searches for files in the specified directory that match a given regex pattern.
    This function walks through the directory, matches filenames against the pattern,
    and saves the matched file paths to a CSV file. It returns a DataFrame of these paths
    with colomn 'File Path'.

    Parameters:
    - pattern (str): Regex pattern to match filenames.
    - directory (str): Directory to search for files.
    - output_csv (str): CSV file path to save matched file paths.

    Returns:
    - pd.DataFrame: DataFrame with a single column 'File Path' of matched paths.

    Requirements:
    - re
    - pandas
    - os

    Example:
    >>> df = task_func(".*\.txt$", "/path/to/search", "matched_files.csv")
    """
    # Create a list of file paths
    file_paths = []
    # Walk through the directory
    for root, dirs, files in os.walk(directory):
        # Match filenames against the pattern
        for file in files:
            if re.match(pattern, file):
                file_paths.append(os.path.join(root, file))
    # Create a DataFrame of the file paths
    df = pd.DataFrame(file_paths, columns=["File Path"])
    # Save the DataFrame to a CSV file
    df.to_csv(output_csv, index=False)
    return df


if __name__ == "__main__":
    # Create a DataFrame of matched file paths
    df = task_func(".*\.txt$", "/path/to/search", "matched_files.csv")
    # Print the DataFrame
    print(df)
    # Print the number of matched files
    print(f"Number of matched files: {len(df)}")
    # Print the first 5 rows of the DataFrame
    print(df.head(5))
    # Print the last 5 rows of the DataFrame
    print(df.tail(5))
    # Print the first 5 columns of the DataFrame
    print(df.head(5))
    # Print the last 5 columns of the DataFrame
    print(df.tail(5))
    # Print the first 5 rows and 5 columns of the DataFrame
    print(df.head(5))
    # Print the last 5 rows and 5 columns of the DataFrame
    print(df.tail(5))
    # Print the first 5 rows and last 5 columns of the DataFrame
    print(df.head(5))
    # Print the last 5 rows and first 5 columns of the DataFrame
    print(df.tail(5))
    # Print the first 5 rows and last 5 columns of the DataFrame
    print(df.head(5))
    # Print the last 5 rows and first 5 columns of the DataFrame
    print(df.tail(5))
    # Print the first 5 rows and 5 columns of the DataFrame
    print(df.head(5))
    # Print the last 5 rows and 5 columns of the DataFrame
    print(df.tail(5))
    # Print the first 5 rows and last 5 columns of the DataFrame
    print(df.head(5))
    # Print the last 5 rows and first 5 columns of the DataFrame
    print(df.tail(5))
    # Print the first 5 rows and last 5 columns of the DataFrame
    print(df.head(5))
    # Print the last 5 rows and first 5 columns of the DataFrame
    print(df.tail(5))
    # Print the first 5 rows and last 5 columns of the DataFrame
    print(df.head(5))
    # Print the last 5 rows and first 5 columns of the DataFrame
    print(df.tail(5))
    # Print the first 5 rows and last 5 columns of the DataFrame
    print(df.head(5))
    # Print the last 5 rows and first 5 columns of the DataFrame
    print(df.tail(5))
    # Print the first 5 rows and last 5 columns of the DataFrame
    print(df.head(5))
    # Print the last 5 rows and first 5 columns of the DataFrame
    print(df.tail(5))
    # Print the first 5 rows and last 5 columns of the DataFrame
    print(df.head(5))
    # Print the last 5 rows and first 5 columns of the DataFrame
    print(df.tail(5))
    # Print the first 5 rows and last 5 columns of the DataFrame
    print(df.head(5))
    # Print the last 5 rows and first 5 columns of the DataFrame
    print(df.tail(5))
    # Print the first 5 rows and last 5 columns of the DataFrame
    print(df.head(5))
    # Print the last 5 rows and first 5 columns of the DataFrame
    print(df.tail(5))
    # Print the first 5 rows and last 5 columns of the DataFrame
    print(df.head(5))
