import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def task_func(rows=5, cols=5):
    """
    Generates a DataFrame with random numerical data and visualizes this data in a stacked bar chart for
    specified categories.

    Parameters:
    rows (int, optional): Number of rows for the DataFrame. Defaults to 5.
    cols (int, optional): Number of columns for the DataFrame, corresponding to the number of categories.
    Defaults to 5, with a maximum of 5 categories ("A", "B", "C", "D", "E").

    Returns:
    matplotlib.axes._axes.Axes: The Axes object displaying the stacked bar chart.

    Raises:
    ValueError: If the number of columns exceeds the number of available categories.
    """
    # Define the maximum number of categories
    max_categories = 5
    categories = ["A", "B", "C", "D", "E"]

    # Check if the number of columns exceeds the available categories
    if cols > max_categories:
        raise ValueError(f"The number of columns cannot exceed {max_categories}.")

    # Generate random data
    data = np.random.rand(rows, cols)

    # Create a DataFrame
    df = pd.DataFrame(data, columns=categories[:cols])

    # Plot the stacked bar chart
    ax = df.plot(kind='bar', stacked=True)

    # Show the plot
    plt.show()

    return ax

# Example usage
# ax = task_func(3, 3)