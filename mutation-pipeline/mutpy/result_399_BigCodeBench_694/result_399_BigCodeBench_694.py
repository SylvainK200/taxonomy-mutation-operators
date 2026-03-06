import itertools
import random

def task_func(t, n):
    """
    Generate all combinations from a tuple with length n and return a random combination of length n.
    
    Parameters:
    - t (tuple): The tuple.
    - n (int): The length of the combinations.
    
    Returns:
    - tuple: A combination of the input tuple.
    """
    # Generate all combinations of length n
    combinations = list(itertools.combinations(t, n))
    
    # Return a random combination
    return random.choice(combinations)

# Example usage
random.seed(42)
print(task_func((1, 2, 3, 4), 2))  # Output: (3, 4)