import pandas as pd
import matplotlib.pyplot as plt

def task_func(df):
    """
    Draw and return the daily turnover line chart from a pandas DataFrame.

    Parameters:
    df (DataFrame): A pandas DataFrame with 'Date' and 'Sales' columns.

    Returns:
    Axes: Matplotlib Axes object with the line chart.

    Raises:
    ValueError: If 'df' is not a DataFrame or lacks 'Date' or 'Sales' columns, or has no data to plot.
    """
    # Check if the input is a DataFrame
    if not isinstance(df, pd.DataFrame):
        raise ValueError("Input must be a pandas DataFrame.")

    # Check if the DataFrame contains 'Date' and 'Sales' columns
    if 'Date' not in df.columns or 'Sales' not in df.columns:
        raise ValueError("DataFrame must contain 'Date' and 'Sales' columns.")

    # Check if the DataFrame is empty
    if df.empty:
        raise ValueError("DataFrame is empty. No data to plot.")

    # Ensure 'Date' column is of datetime type
    df['Date'] = pd.to_datetime(df['Date'])

    # Plot the data
    fig, ax = plt.subplots()
    ax.plot(df['Date'], df['Sales'], label='Sales')

    # Set the title and labels
    ax.set_title('Daily Turnover')
    ax.set_xlabel('Date')
    ax.set_ylabel('Sales')

    # Improve date formatting on x-axis
    fig.autofmt_xdate()

    # Return the Axes object
    return ax