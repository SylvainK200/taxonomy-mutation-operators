import collections
from itertools import zip_longest
from random import choices

def task_func(l1, l2, K=10):
    # Step 1: Combine the lists by alternating elements
    combined = [item for pair in zip_longest(l1, l2) for item in pair if item is not None]
    
    # Step 2: Create a random sample of size K from the combined list
    sample = choices(combined, k=K)
    
    # Step 3: Calculate the frequency of each element in the sample
    frequency = collections.Counter(sample)
    
    return frequency

# Example usage
if __name__ == "__main__":
    import random
    random.seed(32)
    l1 = list(range(10))
    l2 = list(range(10, 20))
    freq = task_func(l1, l2)
    print(freq)