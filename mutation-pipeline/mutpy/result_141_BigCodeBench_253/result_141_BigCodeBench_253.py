import numpy as np
import random
import matplotlib.pyplot as plt

# Constants
COLORS = ['b', 'g', 'r', 'c', 'm', 'y', 'k']

def task_func(ax):
    """
    Generate a random sine wave function and draw it on a provided matplotlib polar subplot 'ax'. 
    The function randomly selects a color from a predefined list and sets a random position for radial labels.

    Parameters:
    ax (matplotlib.axes._axes.Axes): The ax to plot on.

    Returns:
    str: The color code (as a string) of the plotted function.
    """
    # Generate random parameters for the sine wave
    amplitude = random.uniform(0.5, 1.5)  # Random amplitude between 0.5 and 1.5
    frequency = random.uniform(1, 3)      # Random frequency between 1 and 3
    phase = random.uniform(0, 2 * np.pi)  # Random phase shift between 0 and 2*pi

    # Generate theta values
    theta = np.linspace(0, 2 * np.pi, 100)

    # Calculate the sine wave
    r = amplitude * np.sin(frequency * theta + phase)

    # Randomly select a color
    color = random.choice(COLORS)

    # Plot the sine wave on the polar subplot
    ax.plot(theta, r, color=color)

    # Randomly set the position of the radial labels
    ax.set_rlabel_position(random.uniform(0, 360))

    return color

# Example usage
if __name__ == "__main__":
    random.seed(0)
    fig = plt.figure()
    ax = fig.add_subplot(111, polar=True)
    color = task_func(ax)
    print("Color used:", color)
    plt.show()