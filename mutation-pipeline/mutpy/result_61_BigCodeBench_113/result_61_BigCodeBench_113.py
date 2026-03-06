import json
from collections import Counter
import random

def task_func(my_dict, keys):
    if len(set(keys)) != 10:
        raise ValueError("The 'keys' list must contain exactly 10 unique elements.")
    
    # Add 10 random elements to the dictionary
    for key in keys:
        my_dict[key] = random.randint(1, 100)
    
    # Save the updated dictionary to a JSON file
    json_path = 'updated_dictionary.json'
    with open(json_path, 'w') as json_file:
        json.dump(my_dict, json_file)
    
    # Count the occurrences of each key
    key_counts = Counter(my_dict.keys())
    
    # Save the key counts to a text file
    txt_path = 'key_frequencies.txt'
    with open(txt_path, 'w') as txt_file:
        for key, count in key_counts.items():
            txt_file.write(f"{key}: {count}\n")
    
    return my_dict, json_path, txt_path

# Example usage
result, json_path, txt_path = task_func({'first_key': 1, 'second_key': 2}, ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j'])
print(result)
print(json_path)
print(txt_path)