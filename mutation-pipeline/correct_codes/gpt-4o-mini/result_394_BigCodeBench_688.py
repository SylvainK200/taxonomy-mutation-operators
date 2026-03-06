import pandas as pd
from sklearn.preprocessing import StandardScaler

def task_func(df):
    """
    Given a Pandas DataFrame with random numeric values, standardize it with the standard scaler from sklearn.

    Parameters:
    - df (DataFrame): The DataFrame to be standardized.
    
    Returns:
    - df_standardized (DataFrame): The standardized DataFrame.
    """
    # Initialize the StandardScaler
    scaler = StandardScaler()
    
    # Fit and transform the data
    standardized_data = scaler.fit_transform(df)
    
    # Create a new DataFrame with the standardized data
    df_standardized = pd.DataFrame(standardized_data, columns=df.columns)
    
    return df_standardized

# Example usage:
# df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
# print(task_func(df))