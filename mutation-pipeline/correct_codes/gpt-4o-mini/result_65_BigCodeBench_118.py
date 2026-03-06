import os
import shutil


def task_func(directory, backup_directory):
    # Ensure the backup directory exists
    if not os.path.exists(backup_directory):
        os.makedirs(backup_directory)

    # List to store paths of copied files
    copied_files = []

    # Iterate over files in the specified directory
    for filename in os.listdir(directory):
        # Check if the file is a JSON file
        if filename.endswith('.json'):
            # Construct full file paths
            source_file = os.path.join(directory, filename)
            destination_file = os.path.join(backup_directory, filename)

            # Copy the file to the backup directory
            shutil.copy2(source_file, destination_file)

            # Add the destination file path to the list
            copied_files.append(destination_file)

    return copied_files