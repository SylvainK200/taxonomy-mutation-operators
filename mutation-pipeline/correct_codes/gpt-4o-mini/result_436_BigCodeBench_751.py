import random
from collections import Counter

def task_func(values, weights, n_samples):
    """
    Sample random numbers based on a given weighted distribution and return a histogram of the samples.

    Parameters:
    - values (list): List of values to be sampled from.
    - weights (list): List of weights corresponding to the values.
    - n_samples (int): Number of samples to be drawn.

    Returns:
    - histogram (dict): A histogram as a dictionary with the values as keys and counts as values.
    """
    # Sample n_samples values based on the given weights
    samples = random.choices(values, weights=weights, k=n_samples)
    
    # Create a histogram using Counter
    histogram = Counter(samples)
    
    return dict(histogram)

# Example usage
if __name__ == "__main__":
    random.seed(42)
    result = task_func([1, 2, 3], [3, 2, 1], 1000)
    print(result)