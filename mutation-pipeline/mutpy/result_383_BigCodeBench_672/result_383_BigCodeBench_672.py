import csv

def task_func(filename):
    """
    Read a CSV file, inverse the order of the lines and write the inverted lines back into the file. Then reset the cursor to the beginning of the file.

    Parameters:
    - filename (str): The name of the CSV file.

    Returns:
    - filename (str): The name of the CSV file.
    """
    # Open the file for reading
    with open(filename, mode='r', newline='') as file:
        reader = csv.reader(file)
        lines = list(reader)  # Read all lines into a list

    # Reverse the order of the lines
    lines.reverse()

    # Open the file for writing
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(lines)  # Write the reversed lines back to the file

    # Return the filename
    return filename

# Example usage
# print(task_func('file.csv'))