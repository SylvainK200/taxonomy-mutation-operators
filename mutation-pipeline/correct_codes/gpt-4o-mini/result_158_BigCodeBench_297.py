import itertools
import collections

def task_func(elements, subset_size):
    """
    Generate all 2-element subsets of a tuple and count the occurrences of each sum in the subsets.

    Returns:
    dict: A dictionary with the sums and their counts.
    """
    # Generate all 2-element combinations of the input elements
    subsets = itertools.combinations(elements, subset_size)
    
    # Calculate the sum of each subset
    sums = (sum(subset) for subset in subsets)
    
    # Count the occurrences of each sum
    sum_counts = collections.Counter(sums)
    
    return dict(sum_counts)

# Example usage
result = task_func((1, 2, 3, 4, 5), 2)
print(result)  # Output: {3: 1, 4: 1, 5: 2, 6: 2, 7: 2, 8: 1, 9: 1}