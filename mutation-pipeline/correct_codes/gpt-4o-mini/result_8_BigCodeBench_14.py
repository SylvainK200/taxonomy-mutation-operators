import configparser
import os
import shutil

def task_func(config_file_path, archive_dir='/home/user/archive'):
    # Step 1: Read the configuration file
    config = configparser.ConfigParser()
    
    if not os.path.exists(config_file_path):
        raise FileNotFoundError(f"The configuration file '{config_file_path}' does not exist.")
    
    config.read(config_file_path)
    
    # Step 2: Extract the project directory from the config
    if 'Project' not in config or 'directory' not in config['Project']:
        raise ValueError("The configuration file is missing the 'Project' section or 'directory' option.")
    
    project_dir = config['Project']['directory']
    
    if not os.path.exists(project_dir):
        raise FileNotFoundError(f"The project directory '{project_dir}' does not exist.")
    
    # Step 3: Ensure the archive directory exists
    os.makedirs(archive_dir, exist_ok=True)
    
    # Step 4: Create a ZIP archive of the project directory
    try:
        base_name = os.path.basename(os.path.normpath(project_dir))
        archive_path = os.path.join(archive_dir, base_name)
        shutil.make_archive(archive_path, 'zip', project_dir)
    except Exception as e:
        raise Exception(f"Failed to create ZIP archive: {e}")
    
    # Step 5: Return success
    return True

# Example usage:
# task_func("/path/to/config.ini")