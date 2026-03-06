import os
import shutil

def task_func(directory, backup_directory):
    """
    Scans a specified directory for JSON files and copies them to a backup directory.
    If the backup directory does not exist, it is created.
    The function returns a list of paths to the copied files in the backup directory.

    Parameters:
    - directory (str): The path of the directory to scan for JSON files.
    - backup_directory (str): The path of the directory where JSON files will be backed up.

    Returns:
    - list: Paths to the copied JSON files in the backup directory.

    Note: The function assumes that the source directory exists and contains JSON files.

    Requirements:
    - os
    - shutil

    Examples:
    >>> directory = 'path/to/source'
    >>> backup_directory = 'path/to/backup'
    >>> type(task_func(directory, backup_directory)) is list
    True
    >>> all(file.endswith('.json') for file in task_func(directory, backup_directory))
    True
    """
    # Check if the backup directory exists.
    if not os.path.exists(backup_directory):
        # If it does not exist, create it.
        os.mkdir(backup_directory)

    # Create a list to store the paths to the copied files.
    copied_files = []

    # Scan the source directory for JSON files.
    for file in os.listdir(directory):
        # If the file is a JSON file, copy it to the backup directory.
        if file.endswith('.json'):
            shutil.copy(os.path.join(directory, file), backup_directory)
            # Add the path to the copied file to the list.
            copied_files.append(os.path.join(backup_directory, file))

    # Return the list of paths to the copied files.
    return copied_files


if __name__ == '__main__':
    # Test the function.
    directory = 'path/to/source'
    backup_directory = 'path/to/backup'
    print(task_func(directory, backup_directory))

    # The expected output is:
    # [
    #     'path/to/backup/file1.json',
    #     'path/to/backup/file2.json',
    #     'path/to/backup/file3.json',
    #     'path/to/backup/file4.json',
    #     'path/to/backup/file5.json',
    #     'path/to/backup/file6.json',
    #     'path/to/backup/file7.json',
    #     'path/to/backup/file8.json',
    #     'path/to/backup/file9.json',
    #     'path/to/backup/file10.json',
    #     'path/to/backup/file11.json',
    #     'path/to/backup/file12.json',
    #     'path/to/backup/file13.json',
    #     'path/to/backup/file14.json',
    #     'path/to/backup/file15.json',
    #     'path/to/backup/file16.json',
    #     'path/to/backup/file17.json',
    #     'path/to/backup/file18.json',
    #     'path/to/backup/file19.json',
    #     'path/to/backup/file20.json',
    #     'path/to/backup/file21.json',
    #     'path/to/backup/file22.json',
    #     'path/to/backup/file23.json',
    #     'path/to/backup/file24.json',
    #     'path/to/backup/file25.json',
    #     'path/to/backup/file26.json',
    #     'path/to/backup/file27.json',
    #     'path/to/backup/file28.json',
    #     'path/to/backup/file29.json',
    #     'path/to/backup/file30.json',
    #     'path/to/backup/file31.json',
    #     'path/to/backup/file32.json',
    #     'path/to/backup/file33.json',
    #     'path/to/backup/file34.json',
    #     'path/to/backup/file35.json',
    #     'path/to/backup/file36.json',
    #     'path/to/backup/file37.json',
    #     'path/to/backup/file38.json',
    #     'path/to/backup/file39.json',
    #     'path/to/backup/file40.json',
    #     'path/to/backup/file41.json',
    #     'path/to/backup/file42.json',
    #     '