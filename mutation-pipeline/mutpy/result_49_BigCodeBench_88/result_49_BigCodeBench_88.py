import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

def task_func(start_date, end_date, seed=42):
    # Set the random seed for reproducibility
    np.random.seed(seed)
    
    # Generate a date range from start_date to end_date
    date_range = pd.date_range(start=start_date, end=end_date)
    
    # Generate random sales data for each date
    sales_data = np.random.randint(0, 501, size=len(date_range))
    
    # Create a DataFrame with the generated data
    data = pd.DataFrame({'Date': date_range, 'Sales': sales_data})
    
    # Plot the sales data
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(data['Date'], data['Sales'], marker='o', linestyle='-')
    ax.set_title('Sales Over Time')
    ax.set_xlabel('Date')
    ax.set_ylabel('Sales')
    ax.grid(True)
    
    # Show the plot
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    
    return data, ax

# Example usage:
# start_date = datetime(2021, 1, 1)
# end_date = datetime(2021, 12, 31)
# data, plot = task_func(start_date, end_date)
# print(data.head())