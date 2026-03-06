from scipy import stats
import matplotlib.pyplot as plt

def task_func(data_dict, data_keys):
    """
    Calculate the correlation between two data series and return a scatter plot along with the correlation coefficient.
    
    Parameters:
    data_dict (dict): The dictionary containing data. Keys should match those provided in data_keys.
    data_keys (list): The list of keys (length of 2) used to access data in data_dict for correlation.
    
    Returns:
    tuple: 
        - float: The correlation coefficient.
        - Axes: The scatter plot of the two data series.
    """
    # Extract the data series from the dictionary using the provided keys
    x_data = data_dict[data_keys[0]]
    y_data = data_dict[data_keys[1]]
    
    # Calculate the Pearson correlation coefficient
    correlation_coefficient, _ = stats.pearsonr(x_data, y_data)
    
    # Create a scatter plot
    fig, ax = plt.subplots()
    ax.scatter(x_data, y_data)
    ax.set_xlabel(data_keys[0])
    ax.set_ylabel(data_keys[1])
    ax.set_title('Scatter Plot with Correlation Coefficient')
    
    # Return the correlation coefficient and the Axes object
    return correlation_coefficient, ax

# Example usage
data_dict = {'X': [1, 2, 3, 4, 5], 'Y': [2, 3, 5, 7, 8]}
data_keys = ['X', 'Y']
correlation, plot = task_func(data_dict, data_keys)
print("Correlation coefficient:", round(correlation, 4))
plt.show()