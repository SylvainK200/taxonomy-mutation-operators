import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

def task_func(mu=0, sigma=1, sample_size=1000, seed=0):
    """
    Generate a sample from a normal distribution with a given mean and a standard deviation and plot the histogram 
    together with the probability density function. Returns the Axes object representing the plot and the empirical
    mean and standard deviation of the sample.

    Parameters:
    - mu (float): The mean of the normal distribution. Default is 0.
    - sigma (float): The standard deviation of the normal distribution. Default is 1.
    - sample_size (int): The size of the sample to generate. Default is 1000.
    - seed (int): Random seed for reproducibility. Default is 0.

    Returns:
    - ax (matplotlib.axes._axes.Axes): Axes object with the plotted histogram and normal PDF, with the title format of 'Normal Distribution with $\\mu = %0.2f, \\sigma = %0.2f$'.
    - float: The empirical mean of the sample.
    - float: The empirical standard deviation of the sample.
    """
    # Set the random seed for reproducibility
    np.random.seed(seed)
    
    # Generate a sample from a normal distribution
    sample = np.random.normal(mu, sigma, sample_size)
    
    # Calculate the empirical mean and standard deviation
    empirical_mean = np.mean(sample)
    empirical_std = np.std(sample)
    
    # Create a histogram of the sample
    fig, ax = plt.subplots()
    ax.hist(sample, bins=30, density=True, alpha=0.6, color='g', label='Sample Histogram')
    
    # Plot the probability density function (PDF)
    xmin, xmax = plt.xlim()
    x = np.linspace(xmin, xmax, 100)
    p = stats.norm.pdf(x, mu, sigma)
    ax.plot(x, p, 'k', linewidth=2, label='Normal PDF')
    
    # Add title and labels
    title = f'Normal Distribution with $\\mu = {mu:.2f}, \\sigma = {sigma:.2f}$'
    ax.set_title(title)
    ax.set_xlabel('Value')
    ax.set_ylabel('Density')
    ax.legend()
    
    # Show the plot
    plt.show()
    
    return ax, empirical_mean, empirical_std

# Example usage
ax, mean, std = task_func(0, 1, 1000)
print(f"Empirical Mean: {mean:.3f}")
print(f"Empirical Std Dev: {std:.3f}")