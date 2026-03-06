import os
import shutil
import glob

def task_func(source_dir, dest_dir, extension):
    """
    Move all files with a particular extension from one directory to another.
    
    Parameters:
    - source_dir (str): The source directory.
    - dest_dir (str): The destination directory.
    - extension (str): The file extension.

    Returns:
    - result (int): The count of files that were moved. 
    """
    # Ensure the destination directory exists
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)

    # Construct the search pattern
    search_pattern = os.path.join(source_dir, f'*{extension}')
    
    # Find all files matching the pattern
    files_to_move = glob.glob(search_pattern)
    
    # Move each file to the destination directory
    for file_path in files_to_move:
        # Extract the file name from the file path
        file_name = os.path.basename(file_path)
        
        # Construct the destination file path
        dest_file_path = os.path.join(dest_dir, file_name)
        
        # Move the file
        shutil.move(file_path, dest_file_path)
    
    # Return the count of moved files
    return len(files_to_move)

# Example usage:
# result = task_func('path_to_source_dir', 'path_to_dest_dir', '.txt')
# print(result)