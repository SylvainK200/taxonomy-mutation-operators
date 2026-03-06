import pandas as pd
from sklearn.preprocessing import StandardScaler

def task_func(df, cols):
    """
    Standardize specified numeric columns in a dataframe.

    Parameters:
    df (DataFrame): The dataframe.
    cols (list): The columns to standardize.

    Returns:
    DataFrame: The dataframe with standardized columns.

    Raises:
    ValueError: If 'df' is not a DataFrame, 'cols' is not a list, or columns in 'cols' don't exist in 'df'.
    """
    # Check if df is a DataFrame
    if not isinstance(df, pd.DataFrame):
        raise ValueError("The input 'df' must be a pandas DataFrame.")
    
    # Check if cols is a list
    if not isinstance(cols, list):
        raise ValueError("The input 'cols' must be a list.")
    
    # Check if all columns in cols exist in the DataFrame
    for col in cols:
        if col not in df.columns:
            raise ValueError(f"The column '{col}' does not exist in the DataFrame.")
    
    # Initialize the StandardScaler
    scaler = StandardScaler()
    
    # Standardize the specified columns
    df[cols] = scaler.fit_transform(df[cols])
    
    return df

# Example usage:
# import numpy as np
# np.random.seed(0)
# df = pd.DataFrame({'A': np.random.normal(0, 1, 1000), 'B': np.random.exponential(1, 1000)})
# df = task_func(df, ['A', 'B'])
# print(df.describe())