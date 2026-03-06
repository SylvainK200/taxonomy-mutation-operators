import itertools
import math
from pandas import Series

def task_func(elements, subset_size, top_n=2):
    # Handle edge cases
    if subset_size > len(elements) or subset_size == 0:
        return 1, Series([])

    # Generate all subsets of the given size
    subsets = itertools.combinations(elements, subset_size)
    
    # Calculate the sum of each subset
    subset_sums = [sum(subset) for subset in subsets]
    
    # Calculate the product of all subset sums
    product_of_sums = math.prod(subset_sums)
    
    # Sort the sums in descending order and get the top_n sums
    top_sums = sorted(subset_sums, reverse=True)[:top_n]
    
    # Return the product and the top_n sums as a pandas Series
    return product_of_sums, Series(top_sums)

# Example usage
prod, sums = task_func((1, 2, 3), 2)
print(prod)  # Output: 60
print(list(sums))  # Output: [5, 4]