import collections
import json
import os

def task_func(data, json_file_name='data.json'):
    """
    Add a new key "a" with the value 1 to the input dictionary, calculate the frequency of its values, and save the updated dictionary along with its frequency distribution to a JSON file. The dictionary is saved under the key 'data' and the frequency distribution under the key 'freq'.

    Parameters:
    data (dict): The input data as a dictionary.
    json_file_name (str): The name of the JSON file to be saved.

    Returns:
    str: The path of the JSON file.
    """
    # Step 1: Add a new key "a" with the value 1 to the input dictionary
    data['a'] = 1

    # Step 2: Calculate the frequency of the dictionary's values
    freq = collections.Counter(data.values())

    # Step 3: Save the updated dictionary and its frequency distribution to a JSON file
    output = {
        'data': data,
        'freq': dict(freq)
    }

    with open(json_file_name, 'w') as json_file:
        json.dump(output, json_file, indent=4)

    # Return the path of the JSON file
    return os.path.abspath(json_file_name)

# Example usage
if __name__ == "__main__":
    import tempfile
    json_file = tempfile.NamedTemporaryFile(delete=False)
    data = {'key1': 'value1', 'key2': 'value2', 'key3': 'value1'}
    print(task_func(data, json_file.name))