import pandas as pd
from scipy.stats import skew

def task_func(df):
    """
    Calculate the skewness of the last column of the dataframe.

    Parameters:
    df (DataFrame): The input dataframe.

    Returns:
    float: The skewness of the last column of the dataframe.

    Raises:
    ValueError: If the input is not a DataFrame or has no columns.
    """
    # Check if the input is a DataFrame
    if not isinstance(df, pd.DataFrame):
        raise ValueError("Input must be a pandas DataFrame.")
    
    # Check if the DataFrame has any columns
    if df.shape[1] == 0:
        raise ValueError("DataFrame must have at least one column.")
    
    # Calculate the skewness of the last column
    last_column = df.iloc[:, -1]
    skewness_value = skew(last_column)
    
    return skewness_value

# Example usage:
# df = pd.DataFrame(np.random.randint(0, 100, size=(100, 4)), columns=list('ABCD'))
# skewness = task_func(df)
# print(skewness)