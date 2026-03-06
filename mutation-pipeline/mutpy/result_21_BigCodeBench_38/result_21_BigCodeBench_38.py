import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# Constants
FEATURE_NAMES = ["Feature 1", "Feature 2", "Feature 3", "Feature 4", "Feature 5"]

def task_func(data_matrix):
    # Standardize the data
    scaler = StandardScaler()
    standardized_data = scaler.fit_transform(data_matrix)
    
    # Calculate the mean of each row
    row_means = standardized_data.mean(axis=1)
    
    # Create a DataFrame
    df = pd.DataFrame(standardized_data, columns=FEATURE_NAMES)
    df['Mean'] = row_means
    
    # Plot the distribution of means
    fig, ax = plt.subplots()
    ax.hist(row_means, bins=10, edgecolor='black')
    ax.set_title('Distribution of Means')
    ax.set_xlabel('Mean Value')
    ax.set_ylabel('Frequency')
    
    # Return the DataFrame and the Axes object
    return df, ax

# Example usage
if __name__ == "__main__":
    data = np.array([[6, 8, 1, 3, 4], [-1, 0, 3, 5, 1]])
    df, ax = task_func(data)
    print(df)
    plt.show()