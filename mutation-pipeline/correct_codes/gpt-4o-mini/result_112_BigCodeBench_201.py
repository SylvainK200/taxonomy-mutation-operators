import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statistics

def task_func(df, column, value):
    # Validate inputs
    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist in the DataFrame.")
    if not isinstance(value, (int, float)):
        raise ValueError("The value must be a number.")
    
    # Extract the column data
    column_data = df[column]
    
    # Calculate the average of the column
    avg = statistics.mean(column_data)
    
    # Find values greater than the average
    greater_than_avg = column_data[column_data > avg].to_numpy()
    
    # Count the number of values greater than the given value
    num_greater_value = len(column_data[column_data > value])
    
    # Plot a histogram
    fig, ax = plt.subplots()
    ax.hist(column_data, bins='auto', alpha=0.7, rwidth=0.85)
    ax.set_title(f'Histogram of {column}')
    ax.set_xlabel(column)
    ax.set_ylabel('Frequency')
    
    # Return the results
    return greater_than_avg, num_greater_value, ax

# Example usage:
# df = pd.DataFrame({'A': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]})
# greater_avg, num_greater_value, ax = task_func(df, 'A', 5)