def task_func(directory, backup_dir='/path/to/backup'):
    import os
    import glob
    import subprocess

    # Check if the specified directory exists
    if not os.path.exists(directory):
        raise FileNotFoundError(f"The directory {directory} does not exist.")

    # Find all '.log' files in the directory
    log_files = glob.glob(os.path.join(directory, '*.log'))

    # If no log files are found, return a message
    if not log_files:
        return 'No logs found to backup'

    # Ensure the backup directory exists
    os.makedirs(backup_dir, exist_ok=True)

    # Define the path for the backup file
    backup_file_path = os.path.join(backup_dir, 'logs_backup.tar.gz')

    # Create a tar.gz archive of the log files
    try:
        subprocess.run(['tar', '-czf', backup_file_path] + log_files, check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Failed to create backup: {e}")

    # Delete the original log files after backup
    for log_file in log_files:
        os.remove(log_file)

    # Return the path to the backup file
    return backup_file_path