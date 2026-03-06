from collections import Counter
import itertools

def task_func(d):
    # Use itertools.chain to flatten all the lists in the dictionary into a single iterable
    all_numbers = itertools.chain.from_iterable(d.values())
    
    # Use Counter to count the occurrences of each integer
    count_dict = Counter(all_numbers)
    
    # Convert the Counter object to a regular dictionary and return it
    return dict(count_dict)

# Example usage
d = {'a': [1, 2, 3, 1], 'b': [3, 4, 5], 'c': [1, 2]}
count_dict = task_func(d)
print(count_dict)  # Output: {1: 3, 2: 2, 3: 2, 4: 1, 5: 1}