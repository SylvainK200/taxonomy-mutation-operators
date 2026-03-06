import difflib
import gzip

def task_func(file_path1, file_path2):
    """
    Compares the contents of two gzip files and returns a string describing the differences between them.
    It reads the contents of each file, then uses difflib to compute and return the differences. 
    Only differences are returned, with an empty string indicating no differences.

    Parameters:
    file_path1 (str): The file path of the first gzip file.
    file_path2 (str): The file path of the second gzip file.

    Returns:
    str: A string describing the differences between the two files' contents.
    """
    # Read the contents of the first gzip file
    with gzip.open(file_path1, 'rt', encoding='utf-8') as f1:
        content1 = f1.readlines()

    # Read the contents of the second gzip file
    with gzip.open(file_path2, 'rt', encoding='utf-8') as f2:
        content2 = f2.readlines()

    # Use difflib to compute the differences
    diff = difflib.unified_diff(content1, content2, lineterm='')

    # Join the differences into a single string
    diff_result = '\n'.join(diff)

    return diff_result

# Example usage:
# result = task_func('file1.gz', 'file2.gz')
# print(result)