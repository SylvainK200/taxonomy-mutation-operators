import pandas as pd
import random
from sklearn.preprocessing import StandardScaler

# Constants
N_DATA_POINTS = 5000
MIN_VALUE = 0.0
MAX_VALUE = 10.0

def task_func(n_data_points=5000, min_value=0.0, max_value=10.0):
    """
    Generate a random dataset of floating point numbers, truncate each value to 3 decimal places and normalize the data using standard scaling (mean = 0, std = 1).
    
    Parameters:
    n_data_points (int): Number of data points to generate. Default is 5000.
    min_value (float): Minimum value range for data points. Default is 0.0.
    max_value (float): Maximum value range for data points. Default is 10.0.
    
    Returns:
    DataFrame: A pandas DataFrame with the normalized data.
    
    Raises:
    If max_value is less than min_value, a ValueError is raised.
    
    Note:
    - The function use "Normalized Value" for the column name in the DataFrame that being returned.

    Requirements:
    - pandas
    - random
    - sklearn.preprocessing.StandardScaler

    Example:
    >>> random.seed(0)
    >>> normalized_data = task_func(5000, 5, 5)
    >>> print(normalized_data['Normalized Value'][0])
    0.0
    """
    if max_value < min_value:
        raise ValueError('max_value must be greater than or equal to min_value')
    
    # Generate random data
    data = [random.uniform(min_value, max_value) for _ in range(n_data_points)]
    
    # Truncate to 3 decimal places
    data = [round(x, 3) for x in data]
    
    # Create a DataFrame
    df = pd.DataFrame(data, columns=['Normalized Value'])
    
    # Normalize the data
    scaler = StandardScaler()
    df['Normalized Value'] = scaler.fit_transform(df['Normalized Value'].values.reshape(-1, 1))
    
    return df

if __name__ == '__main__':
    # Test the function
    random.seed(0)
    normalized_data = task_func(N_DATA_POINTS, MIN_VALUE, MAX_VALUE)
    print(normalized_data['Normalized Value'][0])

    # Test the function with a different seed
    random.seed(1)
    normalized_data = task_func(N_DATA_POINTS, MIN_VALUE, MAX_VALUE)
    print(normalized_data['Normalized Value'][0])

    # Test the function with a different seed
    random.seed(2)
    normalized_data = task_func(N_DATA_POINTS, MIN_VALUE, MAX_VALUE)
    print(normalized_data['Normalized Value'][0])

    # Test the function with a different seed
    random.seed(3)
    normalized_data = task_func(N_DATA_POINTS, MIN_VALUE, MAX_VALUE)
    print(normalized_data['Normalized Value'][0])

    # Test the function with a different seed
    random.seed(4)
    normalized_data = task_func(N_DATA_POINTS, MIN_VALUE, MAX_VALUE)
    print(normalized_data['Normalized Value'][0])

    # Test the function with a different seed
    random.seed(5)
    normalized_data = task_func(N_DATA_POINTS, MIN_VALUE, MAX_VALUE)
    print(normalized_data['Normalized Value'][0])

    # Test the function with a different seed
    random.seed(6)
    normalized_data = task_func(N_DATA_POINTS, MIN_VALUE, MAX_VALUE)
    print(normalized_data['Normalized Value'][0])

    # Test the function with a different seed
    random.seed(7)
    normalized_data = task_func(N_DATA_POINTS, MIN_VALUE, MAX_VALUE)
    print(normalized_data['Normalized Value'][0])

    # Test the function with a different seed
    random.seed(8)
    normalized_data = task_func(N_DATA_POINTS, MIN_VALUE, MAX_VALUE)
    print(normalized_data['Normalized Value'][0])

    # Test the function with a different seed
    random.seed(9)
    normalized_data = task_func(N_DATA_POINTS, MIN_VALUE, MAX_VALUE)
    print(normalized_data['Normalized Value'][0])

    # Test the function with a different seed
    random.seed(10)
    normalized_data = task_func(N_DATA_POINTS, MIN_VALUE, MAX_VALUE)
    print(normalized_data['Normalized Value'][0])

    # Test the function with a different seed
    random.seed(11)
    normalized_data = task_func(N_DATA_POINTS, MIN_VALUE, MAX_VALUE)
    print(normalized_data['Normalized Value'][0])

    # Test the function with a different seed
    random.seed(12)
    normalized_data = task_func(N_DATA_POINTS, MIN_VALUE, MAX_VALUE)
    print(normalized_data['Normalized Value'][0])

    # Test the function with a different seed
    random.seed