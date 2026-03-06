import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import zscore

def task_func(data_matrix):
    # Calculate the Z-scores for each row
    z_scores = zscore(data_matrix, axis=1)
    
    # Create a DataFrame with Z-scores
    num_features = data_matrix.shape[1]
    columns = [f'Feature {i+1}' for i in range(num_features)]
    df = pd.DataFrame(z_scores, columns=columns)
    
    # Calculate the mean of Z-scores for each row and add as a new column
    df['Mean'] = df.mean(axis=1)
    
    # Calculate the correlation matrix of the Z-scores
    correlation_matrix = df.iloc[:, :-1].corr()
    
    # Plot the heatmap of the correlation matrix
    plt.figure(figsize=(10, 8))
    ax = sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', cbar_kws={'label': 'Correlation Coefficient'})
    plt.title('Correlation Matrix of Z-scores')
    plt.show()
    
    return df, ax

# Example usage
if __name__ == "__main__":
    data = np.array([[6, 8, 1, 3, 4], [-1, 0, 3, 5, 1]])
    df, ax = task_func(data)
    print(df)