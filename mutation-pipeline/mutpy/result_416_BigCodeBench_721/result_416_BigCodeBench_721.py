import os
import csv
from collections import Counter

def task_func(file_path):
    """
    This function reads the specified CSV file, counts the frequency of each word, and returns the most common word 
    along with its frequency.

    Parameters:
    - file_path (str): The path to the CSV file.

    Returns:
    - tuple: The most common word and its frequency, or None if the file doesn't exist or is empty.
    """
    if not os.path.exists(file_path):
        return None

    word_counter = Counter()

    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        csvreader = csv.reader(csvfile)
        for row in csvreader:
            for cell in row:
                words = cell.split()
                word_counter.update(words)

    if not word_counter:
        return None

    most_common_word, frequency = word_counter.most_common(1)[0]
    return most_common_word, frequency