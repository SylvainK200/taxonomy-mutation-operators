import numpy as np

def task_func(arr):
    """
    Reverse the order of words separated by '.' in all strings of a numpy array.

    Parameters:
    - arr (numpy array): The numpy array.

    Returns:
    - numpy.ndarray: The numpy array with the strings reversed.
    """
    # Use numpy's vectorized operations to apply the transformation to each element
    reversed_arr = np.array(['.'.join(s.split('.')[::-1]) for s in arr])
    return reversed_arr

# Example usage
arr = np.array(['apple.orange', 'red.green.yellow'])
reversed_arr = task_func(arr)
print(reversed_arr)