import numpy as np
from itertools import chain

def task_func(L):
    """
    Calculate the mean and variance of all elements in a nested list 'L'.
    
    Parameters:
    - L (list): The nested list.
    
    Returns:
    - dict: A dictionary containing the mean and variance.
    
    Example:
    >>> task_func([[1,2,3],[4,5,6]])
    {'mean': 3.5, 'variance': 2.9166666666666665}
    """
    # Flatten the nested list using itertools.chain
    flattened_list = list(chain.from_iterable(L))
    
    # Calculate the mean using numpy
    mean_value = np.mean(flattened_list)
    
    # Calculate the variance using numpy
    variance_value = np.var(flattened_list)
    
    # Return the results in a dictionary
    return {'mean': mean_value, 'variance': variance_value}

# Example usage
result = task_func([[1, 2, 3], [4, 5, 6]])
print(result)  # Output: {'mean': 3.5, 'variance': 2.9166666666666665}