from collections import Counter
import math

def task_func(nested_dict):
    # Initialize a Counter to aggregate values
    aggregated_values = Counter()
    
    # Iterate through each sub-dictionary in the nested dictionary
    for sub_dict in nested_dict.values():
        # Update the Counter with key-value pairs, excluding the "ele" key
        for key, value in sub_dict.items():
            if key != "ele":
                aggregated_values[key] += value
    
    # Apply the sine function to each aggregated value
    result = {key: math.sin(value) for key, value in aggregated_values.items()}
    
    return result

# Example usage
example_dict = {
    'dict1': {'ale': 1, 'ele': 2, 'ile': 3},
    'dict2': {'ele': 4, 'ole': 5, 'ule': 6},
    'dict3': {'ile': 7, 'ale': 8, 'ele': 9}
}

print(task_func(example_dict))