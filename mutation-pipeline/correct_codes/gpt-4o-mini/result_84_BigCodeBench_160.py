import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats
import matplotlib.pyplot as plt

# Constants
COLUMN_NAMES = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']

def task_func(data):
    """
    Processes a given dataset to compute the average of each row, plots the distribution of these averages,
    and evaluates their normality. The function returns these averages as an additional column in a DataFrame,
    the plot of the distribution, and the p-value from the normality test if applicable.

    Parameters:
    data (numpy.array): A 2D numpy array with eight columns representing different data types or categories, with a
    shape of (n_samples, 8).

    Returns:
    tuple: Contains three elements:
        - DataFrame: A pandas DataFrame with the original data and an added 'Average' column.
        - Axes object: The Axes object from the seaborn distribution plot of the averages.
        - float or None: The p-value from the normality test on the averages, or None
        if the test could not be conducted.

    Raises:
    ValueError: If the input data does not have exactly eight columns.
    """
    # Check if the input data has exactly eight columns
    if data.shape[1] != 8:
        raise ValueError("Input data must have exactly eight columns.")
    
    # Create a DataFrame from the input data
    df = pd.DataFrame(data, columns=COLUMN_NAMES)
    
    # Compute the average of each row and add it as a new column
    df['Average'] = df.mean(axis=1)
    
    # Plot the distribution of the averages
    plt.figure(figsize=(8, 6))
    ax = sns.histplot(df['Average'], kde=True)
    plt.title('Distribution of Row Averages')
    plt.xlabel('Average')
    plt.ylabel('Frequency')
    
    # Perform a normality test if there are at least 20 data points
    p_value = None
    if len(df) >= 20:
        _, p_value = stats.normaltest(df['Average'])
    
    # Return the DataFrame, the plot, and the p-value
    return df, ax, p_value

# Example usage
if __name__ == "__main__":
    data = np.array([[1, 2, 3, 4, 4, 3, 7, 1], [6, 2, 3, 4, 3, 4, 4, 1]])
    df, ax, p_value = task_func(data)
    print(df)
    print(p_value)