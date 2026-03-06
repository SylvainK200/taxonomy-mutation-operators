import pandas as pd
import numpy as np
from scipy import stats

def task_func(df):
    """
    Given a Pandas DataFrame with random numeric values test if the data in each column is normally distributed using the Shapiro-Wilk test.

    Parameters:
    - df (DataFrame): A Pandas DataFrame with random numeric values.
    
    Returns:
    - dict: A dictionary with p-values from the Shapiro-Wilk test for each column.
    """
    p_values = {}
    for column in df.columns:
        # Perform the Shapiro-Wilk test
        stat, p_value = stats.shapiro(df[column])
        # Store the p-value in the dictionary
        p_values[column] = p_value
    return p_values

# Example usage
if __name__ == "__main__":
    np.random.seed(42)
    df = pd.DataFrame(np.random.normal(size=(100, 5)))
    p_values = task_func(df)
    print(p_values)