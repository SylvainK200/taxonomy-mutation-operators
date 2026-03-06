import numpy as np
import matplotlib.pyplot as plt

# Constants
BAR_COLOR = ['blue', 'green', 'red', 'cyan', 'magenta', 'yellow', 'black']


def task_func(data_size):
    """
    Generates random numeric data and creates a histogram of the data.
    The color of the histogram bars is randomly selected from a predefined list.

    Parameters:
    data_size (int): The number of data points to generate.

    Returns:
    tuple:
        - ndarray: The array of randomly generated data.
        - str: The color used for the histogram bars.

    Requirements:
    - numpy
    - matplotlib

    Example:
    >>> data, color = task_func(5)
    >>> print(data.shape)
    (5,)
    >>> print(color in ['blue', 'green', 'red', 'cyan', 'magenta', 'yellow', 'black'])
    True
    """
    data = np.random.rand(data_size)
    color = np.random.choice(BAR_COLOR)

    plt.hist(data, color=color)
    plt.show()

    return data, color


if __name__ == '__main__':
    task_func(10)

# This code generates random numeric data and creates a histogram of the data.
# The color of the histogram bars is randomly selected from a predefined list.
# The histogram is displayed using matplotlib.
# The function returns the array of randomly generated data and the color used for the bars.
# The example usage demonstrates how to call the function and print the shape of the data array.
# The color is also checked to be one of the predefined colors.

# Note: The function task_func is defined above.
# You can copy and paste the function definition into your code to use it.
# Make sure to import the necessary libraries (numpy, matplotlib) before using the function.

# Exercise:
# In this exercise, you need to complete the code to generate random numeric data and create a histogram.
# The color of the histogram bars should be randomly selected from a predefined list.
# The histogram should be displayed using matplotlib.
# The function should return the array of randomly generated data and the color used for the bars.
# The example usage demonstrates how to call the function and print the shape of the data array.
# The color is also checked to be one of the predefined colors.

# Good luck aviatrix citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler citizentraveler