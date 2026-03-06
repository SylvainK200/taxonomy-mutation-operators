import re
import numpy as np
from scipy.stats import ttest_rel

def task_func(text1, text2):
    # Use regular expressions to split the text into words
    words1 = re.findall(r'\b\w+\b', text1)
    words2 = re.findall(r'\b\w+\b', text2)
    
    # Check if both lists have the same number of words
    if len(words1) != len(words2):
        return np.nan, np.nan
    
    # Convert the lists of words into arrays of word lengths
    word_lengths1 = np.array([len(word) for word in words1])
    word_lengths2 = np.array([len(word) for word in words2])
    
    # Perform a paired t-test
    t_statistic, p_value = ttest_rel(word_lengths1, word_lengths2)
    
    return t_statistic, p_value

# Example usage
print(task_func('Words, words, words.', 'And more words!'))