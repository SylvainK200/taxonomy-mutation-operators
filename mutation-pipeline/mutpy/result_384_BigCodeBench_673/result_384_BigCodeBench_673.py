import os
import random

def task_func(directory, n_files):
    """
    Create n random txt files in a specific directory, write only a single digit random integer into each file, and then reset the cursor to the beginning of each file.
    The file names start from 'file_1.txt' and increment by 1 for each file.
    
    Parameters:
    - directory (str): The directory in which to generate the files.
    - n_files (int): The number of files to generate.

    Returns:
    - n_files (int): The number of files generated.
    """
    # Ensure the directory exists
    if not os.path.exists(directory):
        os.makedirs(directory)

    for i in range(1, n_files + 1):
        file_name = f'file_{i}.txt'
        file_path = os.path.join(directory, file_name)
        
        # Open the file in write mode
        with open(file_path, 'w+') as file:
            # Write a single digit random integer to the file
            random_digit = random.randint(0, 9)
            file.write(str(random_digit))
            
            # Reset the cursor to the beginning of the file
            file.seek(0)
    
    return n_files

# Example usage:
# random.seed(2)
# print(task_func('/path/to/directory', 5))