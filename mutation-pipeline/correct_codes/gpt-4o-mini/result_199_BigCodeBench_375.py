import numpy as np
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

def task_func(l):
    """
    Perform Principal Component Analysis (PCA) on the given array and record the first two main components.

    Parameters:
    l (numpy array): The input array.

    Returns:
    ax (matplotlib.axes._axes.Axes): Axes object of the generated plot

    Note:
    - This function uses "PCA Result" as the title of the plot.
    - This function uses "First Principal Component" and "Second Principal Component" as the xlabel 
    and ylabel of the plot, respectively.
    """
    # Perform PCA
    pca = PCA(n_components=2)
    principal_components = pca.fit_transform(l)

    # Create a scatter plot of the first two principal components
    fig, ax = plt.subplots()
    ax.scatter(principal_components[:, 0], principal_components[:, 1])

    # Set plot title and labels
    ax.set_title("PCA Result")
    ax.set_xlabel("First Principal Component")
    ax.set_ylabel("Second Principal Component")

    # Show the plot
    plt.show()

    return ax

# Example usage:
# import numpy as np
# l = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])
# ax = task_func(l)