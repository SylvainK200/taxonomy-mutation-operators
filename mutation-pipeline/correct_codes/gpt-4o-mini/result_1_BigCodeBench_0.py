import itertools
from random import shuffle

def task_func(numbers=list(range(1, 3))):
    """
    Calculates the average of the sums of absolute differences between each pair of consecutive numbers 
    for all permutations of a given list. Each permutation is shuffled before calculating the differences.

    Args:
    - numbers (list): A list of numbers. Default is numbers from 1 to 3.
    
    Returns:
    float: The average of the sums of absolute differences for each shuffled permutation of the list.
    """
    # Generate all permutations of the list
    permutations = list(itertools.permutations(numbers))
    
    # Initialize a list to store the sum of differences for each permutation
    sum_of_differences = []
    
    # Iterate over each permutation
    for perm in permutations:
        # Convert the tuple to a list and shuffle it
        perm_list = list(perm)
        shuffle(perm_list)
        
        # Calculate the sum of absolute differences for the shuffled permutation
        sum_diff = sum(abs(perm_list[i] - perm_list[i+1]) for i in range(len(perm_list) - 1))
        
        # Append the result to the list
        sum_of_differences.append(sum_diff)
    
    # Calculate the average of the sums
    average_sum_of_differences = sum(sum_of_differences) / len(sum_of_differences)
    
    return average_sum_of_differences

# Example usage
result = task_func([1, 2, 3])
print(result)