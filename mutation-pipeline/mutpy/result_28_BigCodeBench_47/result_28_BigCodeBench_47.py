import pandas as pd
from sklearn.preprocessing import StandardScaler
import seaborn as sns
import matplotlib.pyplot as plt

def task_func(df):
    """
    Standardize numeric columns in a DataFrame and return the heatmap of the correlation matrix.
    Missing values are replaced by the column's average.

    Parameters:
    - df (pandas.DataFrame): The pandas DataFrame to be standardized.

    Returns:
    - DataFrame: The pandas DataFrame after standardization.
    - Axes: A heatmap of the correlation matrix.
    """
    # Replace missing values with the column's average
    df_filled = df.fillna(df.mean())

    # Standardize the numeric columns
    scaler = StandardScaler()
    df_standardized = pd.DataFrame(scaler.fit_transform(df_filled), columns=df.columns)

    # Compute the correlation matrix
    corr_matrix = df_standardized.corr()

    # Plot the heatmap
    plt.figure(figsize=(10, 8))
    heatmap = sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Matrix Heatmap')
    plt.show()

    return df_standardized, heatmap

# Example usage
if __name__ == "__main__":
    import numpy as np
    df = pd.DataFrame([[1, 2, 3], [4, 5, 6], [7.0, np.nan, 9.0]], columns=["c1", "c2", "c3"])
    standardized_df, heatmap = task_func(df)
    print(standardized_df)