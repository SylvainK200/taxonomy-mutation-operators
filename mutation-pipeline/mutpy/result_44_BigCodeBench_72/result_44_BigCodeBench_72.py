import pandas as pd
import os
import numpy as np
import ast
import matplotlib.pyplot as plt

def task_func(directory):
    # Step 1: Traverse the directory for CSV files
    csv_files = [f for f in os.listdir(directory) if f.endswith('.csv')]
    
    # Step 2: Find the CSV file with the longest filename
    if not csv_files:
        # If no CSV files are found, return an empty DataFrame and None
        return pd.DataFrame(columns=['email', 'list', 'sum', 'mean', 'median']), None
    
    longest_filename = max(csv_files, key=len)
    longest_filepath = os.path.join(directory, longest_filename)
    
    # Step 3: Load the data from the CSV file
    df = pd.read_csv(longest_filepath)
    
    # Step 4: Convert the 'list' column from string to list
    df['list'] = df['list'].apply(ast.literal_eval)
    
    # Step 5: Calculate the sum, mean, and median for each list
    df['sum'] = df['list'].apply(np.sum)
    df['mean'] = df['list'].apply(np.mean)
    df['median'] = df['list'].apply(np.median)
    
    # Step 6: Plot a histogram of the median values
    if df.empty:
        return df, None
    
    ax = df['median'].plot(kind='hist', title='Histogram of Medians')
    plt.xlabel('Median')
    plt.ylabel('Frequency')
    
    # Step 7: Return the DataFrame and the plot
    return df, ax

# Example usage:
# df, ax = task_func('data_directory')