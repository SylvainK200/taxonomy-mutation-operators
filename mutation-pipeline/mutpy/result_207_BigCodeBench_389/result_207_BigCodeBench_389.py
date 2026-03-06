import re
import os
import shutil

def task_func(directory):
    # Define the pattern to search for in filenames
    pattern = re.compile(r'(like|what)', re.IGNORECASE)
    
    # List all files in the directory
    files = os.listdir(directory)
    
    # Filter files that match the pattern
    interesting_files = [f for f in files if pattern.search(f)]
    
    # Create the "Interesting Files" subdirectory if it doesn't exist
    interesting_dir = os.path.join(directory, "Interesting Files")
    os.makedirs(interesting_dir, exist_ok=True)
    
    # Move the interesting files to the new subdirectory
    for file in interesting_files:
        src_path = os.path.join(directory, file)
        dest_path = os.path.join(interesting_dir, file)
        shutil.move(src_path, dest_path)
    
    # Return the list of moved files
    return interesting_files