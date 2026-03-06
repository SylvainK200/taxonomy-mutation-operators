import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def task_func(array_length=100):
    '''
    Generate two arrays of random numbers of a given length, calculate their mean, median, and standard deviation,
    then store these results in a Panda DataFrame 'statistics' with keys 'Array1' and 'Array2'.
    Draw a bar chart to compare these statistics with indices 'Mean', 'Median', and 'Standard Deviation'.

    Parameters:
    - array_length (int, optional): The length of the arrays to be generated. Default is 100.

    Returns:
    - DataFrame: A pandas DataFrame with the statistics of the arrays.
    - Axes: The bar chart plot comparing the statistics.
    '''
    # Generate two arrays of random numbers
    array1 = np.random.rand(array_length)
    array2 = np.random.rand(array_length)
    
    # Calculate statistics
    statistics = {
        'Array1': {
            'Mean': np.mean(array1),
            'Median': np.median(array1),
            'Standard Deviation': np.std(array1)
        },
        'Array2': {
            'Mean': np.mean(array2),
            'Median': np.median(array2),
            'Standard Deviation': np.std(array2)
        }
    }
    
    # Create a DataFrame from the statistics
    df = pd.DataFrame(statistics)
    
    # Plot a bar chart
    ax = df.plot(kind='bar', figsize=(8, 6))
    plt.title('Comparison of Statistics')
    plt.ylabel('Value')
    plt.xticks(rotation=0)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    
    # Show the plot
    plt.show()
    
    return df, ax

# Example usage
# df, ax = task_func(50)