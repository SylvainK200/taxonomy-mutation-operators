import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def task_func(file_path="data.csv", columns=["A", "B", "C"]):
    """
    Read a CSV file into a Pandas DataFrame, convert numeric values into floats,
    and draw a line chart of data in the specified columns.
    In addition, compute the cube-root of the data.

    Parameters:
    - file_path (str): Path to the CSV file. Default is 'data.csv'.
    - columns (list of str): List of column names from the data to plot.
                             Default is ['A', 'B', 'C'].

    Returns:
    tuple: A tuple containing:
        - DataFrame: A pandas DataFrame of the data in the CSV file.
        - Axes: A matplotlib Axes object showing the plotted data.
        - DataFrame: A pandas DataFrame containing the cube-root of the data.
    """
    # Read the CSV file into a DataFrame
    df = pd.read_csv(file_path)

    # Ensure the specified columns are in the DataFrame
    df = df[columns]

    # Convert the specified columns to floats
    df = df.astype(float)

    # Plot the specified columns
    ax = df.plot(kind='line', title='Line Chart of Specified Columns')
    plt.xlabel('Index')
    plt.ylabel('Values')
    plt.grid(True)
    plt.show()

    # Compute the cube-root of the data
    cube_root_df = df.apply(np.cbrt)

    return df, ax, cube_root_df

# Example usage:
# df, ax, croot = task_func('path_to_csv.csv', ['Column1', 'Column2', 'Column3'])