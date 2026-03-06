from datetime import datetime, timedelta
import numpy as np
import matplotlib.pyplot as plt

def task_func(days_in_past=7, random_seed=0):
    """
    Draw a graph of temperature trends over the past week using randomly generated data.

    This function generates random integer temperatures in Celsius with a low of 15 and high of 35.
    To show temperature trend, it plots date on the x-axis and temperature on the y-axis.

    Parameters:
    days_in_past (int, optional): The number of days in the past for which to generate the graph.
                                  Defaults to 7 days.
    random_seed (int, optional): Seed for random number generation. Defaults to 0.

    Returns:
    ax (matplotlib.axes._axes.Axes): Generated plot showing 'Temperature Trend'
                                     with 'Date' on the x-axis and 'Temperature (°C)' on the y-axis.

    Raises:
    ValueError: If days_in_past is less than 1.
    """
    if days_in_past < 1:
        raise ValueError("days_in_past must be at least 1")

    # Set the random seed for reproducibility
    np.random.seed(random_seed)

    # Generate random temperatures
    temperatures = np.random.randint(15, 36, size=days_in_past)

    # Generate dates for the past 'days_in_past' days
    today = datetime.now()
    dates = [today - timedelta(days=i) for i in range(days_in_past)]
    dates.reverse()  # To have the oldest date first

    # Plotting
    fig, ax = plt.subplots()
    ax.plot(dates, temperatures, marker='o')

    # Formatting the plot
    ax.set_title('Temperature Trend')
    ax.set_xlabel('Date')
    ax.set_ylabel('Temperature (°C)')
    ax.grid(True)

    # Rotate date labels for better readability
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Show the plot
    plt.show()

    return ax

# Example usage
if __name__ == "__main__":
    ax = task_func(random_seed=42)