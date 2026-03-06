import math
import yaml

def task_func(yaml_path, key):
    """
    Read a YAML file, apply the cosine to a specific key from the data, and then write the modified data back into the YAML file.
    
    Parameters:
    - yaml_path (str): The path to the YAML file.
    - key (str): The key to take the cosine of.
    
    Returns:
    - data (dict): A dictionary representation of the modified YAML data.
    """
    # Load the YAML file
    with open(yaml_path, 'r') as file:
        data = yaml.safe_load(file)
    
    # Check if the key exists in the data
    if key in data:
        # Apply the cosine function to the value associated with the key
        try:
            original_value = data[key]
            data[key] = math.cos(original_value)
        except TypeError:
            raise ValueError(f"The value for key '{key}' is not a number and cannot be processed with cosine.")
    else:
        raise KeyError(f"The key '{key}' does not exist in the YAML data.")
    
    # Write the modified data back to the YAML file
    with open(yaml_path, 'w') as file:
        yaml.safe_dump(data, file)
    
    # Return the modified data
    return data

# Example usage:
# yaml_data = task_func('data.yaml', 'ele')