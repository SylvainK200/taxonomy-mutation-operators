from random import randint
import matplotlib.pyplot as plt
import numpy as np

def task_func(array_length=100):
    """
    Generate two arrays of random integers and draw a line diagram with the 
    maximum values of the respective elements of the two arrays. Set 'Maximum Values' on its y-axis.

    Parameters:
    - array_length (int): Length of the random arrays to be generated. Default is 100.

    Returns:
    - matplotlib.axes.Axes: Axes object with the plot.
    """
    # Generate two arrays of random integers
    array1 = np.array([randint(0, 100) for _ in range(array_length)])
    array2 = np.array([randint(0, 100) for _ in range(array_length)])
    
    # Calculate the maximum values between corresponding elements
    max_values = np.maximum(array1, array2)
    
    # Plot the maximum values
    fig, ax = plt.subplots()
    ax.plot(max_values, label='Maximum Values')
    ax.set_ylabel('Maximum Values')
    ax.set_xlabel('Index')
    ax.set_title('Line Diagram of Maximum Values')
    ax.legend()
    
    # Show the plot
    plt.show()
    
    return ax

# Example usage
ax = task_func(100)