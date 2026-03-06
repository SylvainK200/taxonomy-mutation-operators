import pandas as pd
import matplotlib.pyplot as plt

def task_func(data):
    """
    Draw a pie chart that shows the job distribution in the given data and return the plot object.

    Parameters:
    data (DataFrame): A pandas DataFrame where each row represents an individual's data, 
                      with columns 'Name' (str), 'Date' (str in format 'dd/mm/yyyy'), and 'Job' (str).

    Returns:
    matplotlib.figure.Figure: The Figure object containing the pie chart.

    Raises:
    - ValueError: If the input data is not a DataFrame.
    """
    if not isinstance(data, pd.DataFrame):
        raise ValueError("Input data must be a pandas DataFrame.")

    # Count the occurrences of each job
    job_counts = data['Job'].value_counts()

    # Create a pie chart
    fig, ax = plt.subplots()
    ax.pie(job_counts, labels=job_counts.index, autopct='%1.1f%%', startangle=90)
    ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.

    # Return the figure object
    return fig

# Example usage:
# data = pd.DataFrame({'Name': ['John', 'Jane', 'Joe'],
#                      'Date': ['01/03/2012', '02/05/2013', '03/08/2014'],
#                      'Job': ['Engineer', 'Doctor', 'Lawyer']})
# fig = task_func(data)
# plt.show()