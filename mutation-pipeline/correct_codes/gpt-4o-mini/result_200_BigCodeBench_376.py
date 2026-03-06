import nltk
import re
from collections import Counter

# Ensure the stopwords dataset is downloaded
nltk.download('stopwords')

# Constants
STOPWORDS = set(nltk.corpus.stopwords.words('english'))

def task_func(text):
    """
    Calculate the frequency of continuous words in a text string. The function splits the text into words, 
    converts them to lowercase, removes punctuation marks and common stopwords (provided as a constant), 
    and then calculates the frequency of each word.

    Parameters:
    text (str): The input text string.

    Returns:
    dict: A dictionary with words as keys and their frequencies as values.
    """
    # Tokenize the text into words
    words = re.findall(r'\b\w+\b', text.lower())
    
    # Remove stopwords
    filtered_words = [word for word in words if word not in STOPWORDS]
    
    # Count word frequencies
    word_counts = Counter(filtered_words)
    
    return dict(word_counts)

# Example usage
print(task_func('This is a sample text. This text is for testing.'))