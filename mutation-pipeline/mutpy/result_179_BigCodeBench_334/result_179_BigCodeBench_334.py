from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

def task_func(documents):
    """
    Calculate the TF-IDF score of the words in a list of documents.
    
    Parameters:
    - documents (list of str): A list of text documents.
    
    Returns:
    pandas.DataFrame: A DataFrame with words as columns and documents as rows, containing the TF-IDF scores.
    """
    # Initialize the TfidfVectorizer
    vectorizer = TfidfVectorizer()

    # Fit and transform the documents to get the TF-IDF matrix
    tfidf_matrix = vectorizer.fit_transform(documents)

    # Get the feature names (words)
    feature_names = vectorizer.get_feature_names_out()

    # Convert the TF-IDF matrix to a pandas DataFrame
    tfidf_df = pd.DataFrame(tfidf_matrix.toarray(), columns=feature_names)

    return tfidf_df

# Example usage
docs = [
    'This is the first document.',
    'This document is the second document.',
    'And this is the third one.',
    'Is this the first document?'
]
tfidf = task_func(docs)
print(tfidf.shape)