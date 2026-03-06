import os
import pandas as pd
import matplotlib.pyplot as plt
from dateutil.parser import parse

OUTPUT_DIR = './output'

def task_func(csv_path=os.path.join(OUTPUT_DIR, 'data.csv'), date_column='date'):
    # Check if the file exists
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"{csv_path} does not exist")
    
    # Read the CSV file
    df = pd.read_csv(csv_path)
    
    # Check if the date column exists in the DataFrame
    if date_column not in df.columns:
        raise ValueError(f"Column '{date_column}' does not exist in the CSV file")
    
    # Convert the date column to datetime objects
    df[date_column] = df[date_column].apply(parse)
    
    # Extract the year from the datetime objects
    df['year'] = df[date_column].dt.year
    
    # Plot a histogram of the year distribution
    ax = df['year'].plot(kind='hist', bins=range(df['year'].min(), df['year'].max() + 1), rwidth=0.8)
    ax.set_xlabel('Year')
    ax.set_ylabel('Frequency')
    ax.set_title('Year Distribution')
    
    # Show the plot
    plt.show()
    
    return ax