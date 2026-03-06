import os
import re

def task_func(pattern, log_dir='/var/log/'):
    try:
        # List all files in the specified directory
        files = os.listdir(log_dir)
        
        # Filter files based on the regex pattern
        matching_files = [f for f in files if re.match(pattern, f)]
        
        # If no files match the pattern, return None
        if not matching_files:
            return None
        
        # Get the full paths of the matching files
        full_paths = [os.path.join(log_dir, f) for f in matching_files]
        
        # Find the most recent file based on modification time
        latest_file = max(full_paths, key=os.path.getmtime)
        
        return latest_file
    
    except Exception as e:
        # Handle exceptions (e.g., directory not found, permission issues)
        print(f"An error occurred: {e}")
        return None

# Example usage
# print(task_func(r'^access.log.[0-9]+$', '/var/log/'))