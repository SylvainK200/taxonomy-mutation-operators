import os
import random
import json

def task_func(directory, n):
    """
    Create n random files in a directory with json content with the key 'number' and a random integer value between 1 and 100, and then reset the cursor to the beginning of each file.

    Parameters:
    - directory (str): The directory in which to generate the files.
    - n (int): The number of files to generate.

    Returns:
    - directory (str): The directory in which the files were generated.
    """
    # Ensure the directory exists
    if not os.path.exists(directory):
        os.makedirs(directory)

    for i in range(n):
        # Generate a random number between 1 and 100
        random_number = random.randint(1, 100)
        
        # Create a JSON object
        data = {'number': random_number}
        
        # Define the file path
        file_path = os.path.join(directory, f'random_file_{i}.json')
        
        # Write the JSON data to the file
        with open(file_path, 'w+') as file:
            json.dump(data, file)
            # Reset the cursor to the beginning of the file
            file.seek(0)
    
    return directory

# Example usage:
# print(task_func('/path/to/directory', 1))