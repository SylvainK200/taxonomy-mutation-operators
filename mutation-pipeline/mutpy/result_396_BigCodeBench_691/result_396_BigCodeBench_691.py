import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import numpy as np

def task_func(df):
    """
    Given a pandas DataFrame with random numeric values, run KMeans clusters on the data and return the labels.

    Parameters:
    - df (DataFrame): The DataFrame to use.

    Returns:
    - labels (np.array): The labels from the KMeans clustering.
    """
    # Standardize the data
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(df)

    # Apply KMeans clustering
    kmeans = KMeans(n_clusters=3, random_state=42)  # Assuming 3 clusters for this example
    kmeans.fit(scaled_data)

    # Return the cluster labels
    return kmeans.labels_

# Example usage
if __name__ == "__main__":
    import numpy as np
    np.random.seed(42)
    df = pd.DataFrame(np.random.rand(500, 2) * 100, columns=['A', 'B']) 
    labels = task_func(df)
    print(labels)