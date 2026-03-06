import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

def task_func(df1, df2, column1="feature1", column2="feature2"):
    # Merge the dataframes on the 'id' column
    merged_df = pd.merge(df1, df2, on='id')
    
    # Extract the specified feature columns
    features = merged_df[[column1, column2]].values
    
    # Apply KMeans clustering
    kmeans = KMeans(n_clusters=2, n_init=10, random_state=42)
    kmeans.fit(features)
    labels = kmeans.labels_
    
    # Plot the results
    fig, ax = plt.subplots()
    scatter = ax.scatter(merged_df[column1], merged_df[column2], c=labels, cmap='viridis')
    
    # Add a color bar
    plt.colorbar(scatter, ax=ax, label='Cluster Label')
    
    # Label the axes
    ax.set_xlabel(column1)
    ax.set_ylabel(column2)
    ax.set_title('KMeans Clustering')
    
    # Return the cluster labels and the Axes object
    return labels, ax

# Example usage:
# df1 = pd.DataFrame({'id': [1, 2, 3], 'feature1': [1.2, 3.4, 5.6]})
# df2 = pd.DataFrame({'id': [1, 2, 3], 'feature2': [2.3, 4.5, 6.7]})
# labels, ax = task_func(df1, df2)