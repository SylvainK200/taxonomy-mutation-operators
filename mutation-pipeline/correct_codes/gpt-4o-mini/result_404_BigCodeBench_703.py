import pandas as pd
from sklearn.cluster import DBSCAN

def task_func(data, cols):
    """
    Perform DBSCAN clustering on the data by transforming it into a DataFrame and recording the clusters in a new column named 'Cluster'.
    Please choose the parameters eps=3 and min_samples=2.
    
    Parameters:
    - data (list): List of lists with the data, where the length of the inner list equals the number of columns
    - cols (list): List of column names
    
    Returns:
    - df (DataFrame): The DataFrame with a new 'Cluster' column.
    """
    # Convert the data into a DataFrame
    df = pd.DataFrame(data, columns=cols)
    
    # Initialize the DBSCAN model with the specified parameters
    dbscan = DBSCAN(eps=3, min_samples=2)
    
    # Fit the model and predict the cluster labels
    clusters = dbscan.fit_predict(df)
    
    # Add the cluster labels to the DataFrame
    df['Cluster'] = clusters
    
    return df

# Example usage
data = [[5.1, 3.5], [4.9, 3.0], [4.7, 3.2]]
cols = ['x', 'y']
df = task_func(data, cols)
print(df)