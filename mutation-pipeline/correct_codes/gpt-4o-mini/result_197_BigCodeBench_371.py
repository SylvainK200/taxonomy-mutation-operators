from sklearn.preprocessing import MinMaxScaler
import pandas as pd
import numpy as np

def task_func(l):
    """
    Scale the input field to the range [0, 1] and display it as a DataFrame.

    Parameters:
    l (numpy array): The input array.

    Returns:
    DataFrame: A pandas DataFrame of the scaled array.

    Requirements:
    - numpy
    - sklearn.preprocessing
    - pandas

    Note:
    - The return DataFrame use 'Scaled Values' as the column name.

    Example:
    >>> import numpy as np
    >>> l = np.array([10, 20, 30, 40, 50])
    >>> df = task_func(l)
    >>> print(int(df.iloc[0]['Scaled Values']))
    0
    """
    # Reshape the input array to a 2D array as required by MinMaxScaler
    l_reshaped = l.reshape(-1, 1)
    
    # Initialize the MinMaxScaler
    scaler = MinMaxScaler()
    
    # Fit and transform the data
    scaled_values = scaler.fit_transform(l_reshaped)
    
    # Convert the scaled values to a pandas DataFrame
    df = pd.DataFrame(scaled_values, columns=['Scaled Values'])
    
    return df

# Example usage
if __name__ == "__main__":
    l = np.array([10, 20, 30, 40, 50])
    df = task_func(l)
    print(df)