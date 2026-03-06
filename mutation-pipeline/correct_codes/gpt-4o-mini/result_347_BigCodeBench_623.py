import matplotlib.pyplot as plt
from itertools import chain
import numpy as np
from sklearn.cluster import KMeans

def task_func(L):
    """
    Convert a list of lists into a list of integers, apply the KMeans clustering, 
    and return a scatter plot 'matplotlib.axes.Axes' with data points color-coded by their cluster.

    Parameters:
    L (list of lists): A list of lists where each sublist contains integers.

    Returns:
    matplotlib.axes.Axes: An Axes object representing the scatter plot.
    """
    # Flatten the list of lists into a single list of integers
    flat_list = list(chain.from_iterable(L))
    
    # Reshape the data to be a 2D array with one feature
    data = np.array(flat_list).reshape(-1, 1)
    
    # Apply KMeans clustering
    kmeans = KMeans(n_clusters=3, random_state=0)
    kmeans.fit(data)
    labels = kmeans.labels_
    
    # Create a scatter plot
    fig, ax = plt.subplots()
    scatter = ax.scatter(range(len(flat_list)), flat_list, c=labels, cmap='viridis')
    
    # Add a color bar
    plt.colorbar(scatter, ax=ax, label='Cluster')
    
    # Set labels and title
    ax.set_xlabel('Index')
    ax.set_ylabel('Value')
    ax.set_title('KMeans Clustering of List of Integers')
    
    return ax

# Example usage
# ax = task_func([[1, 2, 3], [50, 60, 70], [100, 110, 120]])
# plt.show()