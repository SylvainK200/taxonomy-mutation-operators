import pandas as pd
import numpy as np
import json
import os

def task_func(df):
    """
    Given a DataFrame with random values and an 'IntCol' column, transform the 'IntCol' column by a logarithm (base 10) and write it to a `IntCol.json` file as a list. Also return the DataFrame.

    Parameters:
    - df (DataFrame): A pandas DataFrame with a 'IntCol' column.

    Returns:
    - df (DataFrame): A pandas DataFrame to describe the transformed data.
    """
    # Check if 'IntCol' exists in the DataFrame
    if 'IntCol' not in df.columns:
        raise ValueError("DataFrame must contain 'IntCol' column")

    # Apply log10 transformation
    df['IntCol'] = np.log10(df['IntCol'])

    # Convert the transformed column to a list
    int_col_list = df['IntCol'].tolist()

    # Write the list to a JSON file
    with open('IntCol.json', 'w') as json_file:
        json.dump(int_col_list, json_file)

    # Return the transformed DataFrame
    return df

# Example usage
if __name__ == "__main__":
    df = pd.DataFrame({'IntCol': [10, 100, 1000, 10000, 100000]})
    df_transformed = task_func(df)
    print(df_transformed)