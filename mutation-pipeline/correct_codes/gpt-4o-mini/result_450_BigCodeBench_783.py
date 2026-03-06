import os
import shutil

def task_func(src_dir, dest_dir, extension):
    """
    Move all files with a particular extension from one directory to another.

    Parameters:
    - src_dir (str): The source directory.
    - dest_dir (str): The destination directory.
    - extension (str): The file extension.

    Returns:
    - files_moved (int): The number of files moved.
    """
    # Check if source directory exists
    if not os.path.exists(src_dir):
        raise FileNotFoundError(f"Source directory '{src_dir}' does not exist.")
    
    # Check if destination directory exists, if not, create it
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)

    # Initialize the count of files moved
    files_moved = 0

    # Iterate over the files in the source directory
    for filename in os.listdir(src_dir):
        # Check if the file has the specified extension
        if filename.endswith(extension):
            # Construct full file path
            src_file = os.path.join(src_dir, filename)
            dest_file = os.path.join(dest_dir, filename)
            
            # Move the file
            shutil.move(src_file, dest_file)
            
            # Increment the count of files moved
            files_moved += 1

    return files_moved

# Example usage:
# moved_count = task_func('/path/to/src', '/path/to/dest', '.txt')
# print(f"Number of files moved: {moved_count}")