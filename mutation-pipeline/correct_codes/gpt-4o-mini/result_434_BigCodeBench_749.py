from sklearn.preprocessing import MinMaxScaler
import numpy as np

def task_func(myList):
    """
    Normalize a list of numeric values to the range [0, 1] using min-max scaling.

    Parameters:
    - myList (list): List of numerical values to normalize.

    Returns:
    - ndarray: An array of normalized values.

    Example:
    >>> myList = [10, 20, 30, 40, 50]
    >>> task_func(myList)
    array([0.  , 0.25, 0.5 , 0.75, 1.  ])
    """
    # Convert the list to a numpy array and reshape it for the scaler
    data = np.array(myList).reshape(-1, 1)
    
    # Initialize the MinMaxScaler
    scaler = MinMaxScaler()
    
    # Fit the scaler to the data and transform it
    normalized_data = scaler.fit_transform(data)
    
    # Flatten the result to a 1D array and return
    return normalized_data.flatten()

# Example usage
myList = [10, 20, 30, 40, 50]
print(task_func(myList))