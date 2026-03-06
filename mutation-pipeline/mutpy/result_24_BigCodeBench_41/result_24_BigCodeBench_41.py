import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import skew

def task_func(data_matrix):
    """
    Calculate the skew of each row in a 2D data matrix and plot the distribution.

    Parameters:
    - data_matrix (numpy.array): The 2D data matrix.

    Returns:
    pandas.DataFrame: A DataFrame containing the skewness of each row. The skewness is stored in a new column which name is 'Skewness'.
    matplotlib.axes.Axes: The Axes object of the plotted distribution.
    """
    # Calculate skewness for each row
    skewness_values = [skew(row) for row in data_matrix]
    
    # Create a DataFrame with the skewness values
    df = pd.DataFrame({'Skewness': skewness_values})
    
    # Plot the distribution of skewness values
    fig, ax = plt.subplots()
    df['Skewness'].plot(kind='hist', ax=ax, bins=10, edgecolor='black')
    ax.set_title('Distribution of Skewness')
    ax.set_xlabel('Skewness')
    ax.set_ylabel('Frequency')
    
    # Show the plot
    plt.show()
    
    return df, ax

# Example usage
if __name__ == "__main__":
    data = np.array([[6, 8, 1, 3, 4], [-1, 0, 3, 5, 1]])
    df, ax = task_func(data)
    print(df)