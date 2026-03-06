import numpy as np
from itertools import combinations

def task_func(array1, array2):
    if len(array1) != len(array2):
        raise ValueError("Input arrays must have the same length.")
    
    if len(array1) == 0:
        return 0.0
    
    max_distance = 0.0
    
    # Generate all combinations of indices for the arrays
    for (i, j) in combinations(range(len(array1)), 2):
        # Calculate the Euclidean distance between the points
        distance = np.sqrt((array1[j] - array1[i])**2 + (array2[j] - array2[i])**2)
        # Update the maximum distance if the current distance is greater
        if distance > max_distance:
            max_distance = distance
    
    return max_distance

# Example usage
array1 = np.array([2, 3, 4])
array2 = np.array([1, 5, 2])
print(task_func(array1, array2))  # Output: 4.123105625617661