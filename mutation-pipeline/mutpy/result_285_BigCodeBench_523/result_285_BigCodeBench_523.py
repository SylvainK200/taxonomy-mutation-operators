import pandas as pd
def task_func(data):
    """
    Combine a list of dictionaries with the same keys into a single dictionary, turn it into a
    Pandas DataFrame and create a line plot of the data.

    Parameters:
    data (list): A list of dictionaries. The keys are labels and the values are data points.

    Returns:
    matplotlib.axes._axes.Axes or None: Axes object of the plot showing 'Data over Time',
                                                   with 'Time' on the x-axis and 'Data Points' on the y-axis.
                                                   If data is empty, return None.
    """
    if not data:
        return None

    # Convert the list of dictionaries into a DataFrame
    df = pd.DataFrame(data)

    # Create a line plot
    ax = df.plot(title='Data over Time')

    # Set the x-axis label
    ax.set_xlabel('Time')

    # Set the y-axis label
    ax.set_ylabel('Data Points')

    # Return the Axes object
    return ax