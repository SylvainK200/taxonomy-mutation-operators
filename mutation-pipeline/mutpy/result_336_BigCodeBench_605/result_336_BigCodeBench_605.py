import numpy as np
import matplotlib.pyplot as plt

def task_func(matrix):
    """
    Visualize a 2D numeric array (matrix) as a heatmap using matplotlib, specifying a cmap for the color mapping
    and interpolation to control the pixel rendering.
    
    Parameters:
    matrix (array): The 2D numpy array.
    
    Returns:
    ax (matplotlib.axes._axes.Axes): The Axes object with the heatmap of the 'hot' colormap.
    """
    # Create a figure and axis
    fig, ax = plt.subplots()
    
    # Create the heatmap with the 'hot' colormap and interpolation
    cax = ax.imshow(matrix, cmap='hot', interpolation='nearest')
    
    # Add a colorbar to the heatmap
    fig.colorbar(cax)
    
    # Display the heatmap
    plt.show()
    
    # Return the Axes object
    return ax

# Example usage
if __name__ == "__main__":
    matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    ax = task_func(matrix)