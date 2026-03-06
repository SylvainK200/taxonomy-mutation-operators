import os
import random
import string

def task_func(directory, n_files):
    """
    Create n random text files in a specific directory, write a random string to each file, and then reset the cursor to the beginning of each file.

    Parameters:
    - directory (str): The directory in which to generate the files.
    - n_files (int): The number of files to generate.

    Returns:
    - directory (str): The directory in which the files were generated.
    """
    # Ensure the directory exists
    if not os.path.exists(directory):
        os.makedirs(directory)

    for i in range(n_files):
        # Generate a random filename
        filename = f"file_{i+1}.txt"
        file_path = os.path.join(directory, filename)

        # Generate a random string
        random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=20))

        # Write the random string to the file and reset the cursor
        with open(file_path, 'w+') as file:
            file.write(random_string)
            file.seek(0)  # Reset the cursor to the beginning of the file

    return directory

# Example usage:
# task_func('/path/to/directory', 5)