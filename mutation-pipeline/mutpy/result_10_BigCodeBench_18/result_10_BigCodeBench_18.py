def task_func(file):
    import subprocess
    import csv
    import glob
    import random
    import os

    # Check if the file exists and is a CSV file
    if not os.path.isfile(file) or not file.endswith('.csv'):
        return []

    # Define the prefix for the split files
    split_prefix = os.path.join(os.path.dirname(file), 'split_')

    try:
        # Use the 'split' command to divide the file into smaller files
        # Here, we assume each split file should have 1000 lines (adjust as needed)
        subprocess.run(['split', '-l', '1000', file, split_prefix], check=True)

        # Get the list of split files
        split_files = glob.glob(f"{split_prefix}*")

        # Shuffle the lines in each split file
        for split_file in split_files:
            with open(split_file, 'r') as f:
                lines = f.readlines()

            # Shuffle the lines
            random.shuffle(lines)

            # Write the shuffled lines back to the file
            with open(split_file, 'w') as f:
                f.writelines(lines)

        return split_files

    except Exception as e:
        print(f"An error occurred: {e}")
        return []

# Example usage:
# print(task_func('/path/to/file.csv'))