import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

def task_func(df):
    """
    Standardize 'Age' and 'Score' columns in a pandas DataFrame, remove duplicate entries based on 'Name', and plot a scatter plot of these standardized values.

    Parameters:
    df (pandas.DataFrame): DataFrame containing 'Name', 'Age', and 'Score' columns.

    Returns:
    pandas.DataFrame: DataFrame with standardized 'Age' and 'Score', duplicates removed.
    matplotlib.axes.Axes: Axes object of the scatter plot.
    """
    # Remove duplicate entries based on 'Name'
    df_unique = df.drop_duplicates(subset='Name')

    # Standardize 'Age' and 'Score' columns
    scaler = StandardScaler()
    df_unique[['Age', 'Score']] = scaler.fit_transform(df_unique[['Age', 'Score']])

    # Plot a scatter plot of the standardized values
    fig, ax = plt.subplots()
    ax.scatter(df_unique['Age'], df_unique['Score'])
    ax.set_title("Scatter Plot of Standardized Age and Score")
    ax.set_xlabel("Age (standardized)")
    ax.set_ylabel("Score (standardized)")
    plt.show()

    return df_unique, ax

# Example usage
if __name__ == "__main__":
    data = pd.DataFrame([
        {'Name': 'James', 'Age': 30, 'Score': 85},
        {'Name': 'James', 'Age': 35, 'Score': 90},
        {'Name': 'Lily', 'Age': 28, 'Score': 92},
        {'Name': 'Sam', 'Age': 40, 'Score': 88},
        {'Name': 'Nick', 'Age': 50, 'Score': 80}
    ])
    modified_df, plot_axes = task_func(data)
    print(modified_df.head())