import re
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import CountVectorizer

def task_func(df):
    # Filter articles with titles containing "how" or "what"
    keyword_pattern = re.compile(r'\b(how|what)\b', re.IGNORECASE)
    filtered_df = df[df['Title'].apply(lambda title: bool(keyword_pattern.search(title)))]

    # Check if there are any articles to process
    if filtered_df.empty:
        return []

    # Vectorize the content of the filtered articles
    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(filtered_df['Content'])

    # Determine the number of clusters (for simplicity, let's assume 2 clusters)
    num_clusters = 2

    # Apply KMeans clustering
    kmeans = KMeans(n_clusters=num_clusters, random_state=42)
    kmeans.fit(X)

    # Return the cluster labels
    return kmeans.labels_.tolist()

# Example usage
if __name__ == "__main__":
    df_sample = pd.DataFrame({
        'Title': ['How to code?', 'What is Python?', 'The art of programming', 'How to cook?', 'What is life?'],
        'Content': ['This is a tutorial about coding...', 'Python is a programming language...',
                    'Programming is an art...', 'This is a cooking tutorial...', 'Life is complicated...']
    })
    print(task_func(df_sample))