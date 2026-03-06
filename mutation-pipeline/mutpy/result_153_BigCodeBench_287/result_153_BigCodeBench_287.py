from collections import Counter
import os
import json

def task_func(filename, directory):
    # Initialize a Counter to keep track of word counts
    total_word_count = Counter()
    
    # Iterate over all files in the specified directory
    for root, _, files in os.walk(directory):
        for file in files:
            # Check if the file is a .txt file
            if file.endswith('.txt'):
                file_path = os.path.join(root, file)
                # Open and read the file
                with open(file_path, 'r', encoding='utf-8') as f:
                    # Read the file content
                    content = f.read()
                    # Split the content into words and update the Counter
                    words = content.split()
                    total_word_count.update(words)
    
    # Write the word counts to a JSON file
    with open(filename, 'w', encoding='utf-8') as json_file:
        json.dump(total_word_count, json_file)
    
    # Calculate the total number of words
    total_words = sum(total_word_count.values())
    
    return total_words