import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

def task_func(mu=0, sigma=1):
    """
    Draw and return a subplot of a normal distribution with the given mean and standard deviation,
    utilizing numpy's linspace to create an array of 100 linearly spaced numbers between
    `mu - 3*sigma` and `mu + 3*sigma`.

    Parameters:
    mu (float): The mean of the distribution. Default is 0.
    sigma (float): The standard deviation of the distribution. Default is 1.

    Returns:
    matplotlib.axes.Axes: The subplot representing the normal distribution.
    """
    # Create an array of 100 linearly spaced numbers between mu - 3*sigma and mu + 3*sigma
    x = np.linspace(mu - 3*sigma, mu + 3*sigma, 100)
    
    # Calculate the normal distribution's PDF for these x values
    y = norm.pdf(x, mu, sigma)
    
    # Create a plot
    fig, ax = plt.subplots()
    ax.plot(x, y, label=f'Normal Distribution\n$\mu={mu}$, $\sigma={sigma}$')
    
    # Add labels and title
    ax.set_xlabel('x')
    ax.set_ylabel('Probability Density')
    ax.set_title('Normal Distribution')
    ax.legend()
    
    # Return the Axes object
    return ax

# Example usage
# ax = task_func(mu=5, sigma=2)
# plt.show()