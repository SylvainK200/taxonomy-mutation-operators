import numpy as np
from matplotlib import pyplot as plt
from scipy import stats


def task_func(l):
    '''
    Draw a histogram of the given array with a Gaussian fit.

    Parameters:
    l (numpy array): The input array.

    Returns:
    ax (matplotlib.axes._axes.Axes): Axes object with the plot.
    '''
    # Calculate mean and standard deviation
    mean = np.mean(l)
    std_dev = np.std(l)

    # Create a histogram of the data
    fig, ax = plt.subplots()
    count, bins, ignored = ax.hist(l, bins=30, density=True, alpha=0.6, color='g')

    # Fit a Gaussian distribution
    xmin, xmax = plt.xlim()
    x = np.linspace(xmin, xmax, 100)
    p = stats.norm.pdf(x, mean, std_dev)
    ax.plot(x, p, 'k', linewidth=2)

    # Set the title with mean and standard deviation
    ax.set_title(f'Fit results: mu = {mean:.2f},  std = {std_dev:.2f}')

    return ax

# Example usage
if __name__ == "__main__":
    l = np.array([5, 5, 5, 5, 5])
    ax = task_func(l)
    plt.show()