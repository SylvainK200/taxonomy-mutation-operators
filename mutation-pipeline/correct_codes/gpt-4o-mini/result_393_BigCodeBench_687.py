import numpy as np
from scipy.stats import mode

def task_func(list_of_lists):
    """
    Merges a predefined set of lists into a list and finds the mode of the elements in the list.

    Parameters:
    - list_of_lists (list): The list to be processed.

    Returns:
    - tuple: The mode and count of the mode in the merged list.
        - mode_value (np.array): The value that appears most frequently in the merged array.
        - mode_count (int): The frequency count of the mode_value within the merged array.
    """
    # Flatten the list of lists into a single list
    merged_list = [item for sublist in list_of_lists for item in sublist]
    
    # Convert the merged list to a numpy array
    merged_array = np.array(merged_list)
    
    # Find the mode using scipy.stats.mode
    mode_result = mode(merged_array)
    
    # Extract the mode value and its count
    mode_value = mode_result.mode
    mode_count = mode_result.count
    
    return mode_value, mode_count

# Example usage
print(task_func([[1, 1, 3], [4, 5, 6], [7, 8, 9]]))