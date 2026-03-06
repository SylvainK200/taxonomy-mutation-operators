import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def task_func(n_points=100, random_seed=None):
    """
    Generate an array of random 3D dots in the range [0, 1) for each dimension
    and draw them in a 3D scatter plot.

    Parameters:
    n_points (int): The number of points to generate and plot. Default is 100.
    random_seed (int, optional): Seed for the random number generator. Default is None.

    Returns:
    tuple: A tuple containing:
        - points (ndarray): A numpy ndarray of shape (n_points, 3) with the coordinates of the points.
        - plot (Axes3D): A 3D scatter plot of the generated points.
    """
    # Set the random seed if provided
    if random_seed is not None:
        np.random.seed(random_seed)

    # Generate random points in 3D
    points = np.random.rand(n_points, 3)

    # Create a 3D scatter plot
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    ax.scatter(points[:, 0], points[:, 1], points[:, 2])

    # Set labels for axes
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')

    # Show the plot
    plt.show()

    return points, ax

# Example usage
points, plot = task_func(200, random_seed=42)