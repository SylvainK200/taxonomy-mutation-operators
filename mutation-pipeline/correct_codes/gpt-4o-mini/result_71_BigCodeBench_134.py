import pandas as pd
import matplotlib.pyplot as plt

def task_func(df, bins=20):
    """
    Draw a histogram of the last column of the DataFrame and return the plot.

    Parameters:
    - df (DataFrame): The input DataFrame, which must contain at least one column.
    - bins (int, optional): Number of bins for the histogram. Defaults to 20.

    Returns:
    - Axes: A Matplotlib Axes object representing the histogram of the last column. The histogram includes:
      - Title: 'Histogram of ' followed by the name of the last column.
      - X-axis label: 'Value'
      - Y-axis label: 'Frequency'

    Raises:
    - ValueError: If the input is not a DataFrame, or if the DataFrame is empty.
    """
    # Check if the input is a DataFrame
    if not isinstance(df, pd.DataFrame):
        raise ValueError("Input must be a pandas DataFrame.")
    
    # Check if the DataFrame is empty
    if df.empty:
        raise ValueError("DataFrame is empty.")
    
    # Extract the last column
    last_column_name = df.columns[-1]
    last_column_data = df[last_column_name]
    
    # Plot the histogram
    fig, ax = plt.subplots()
    ax.hist(last_column_data, bins=bins, edgecolor='black')
    
    # Set the title and labels
    ax.set_title(f'Histogram of {last_column_name}')
    ax.set_xlabel('Value')
    ax.set_ylabel('Frequency')
    
    # Return the Axes object
    return ax

# Example usage:
# df = pd.DataFrame(np.random.randint(0, 100, size=(100, 4)), columns=list('ABCD'))
# ax = task_func(df)
# plt.show()