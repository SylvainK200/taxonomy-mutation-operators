import heapq
import pandas as pd
from sklearn.preprocessing import StandardScaler

def task_func(df, col1, col2, N=10):
    # Check if the specified columns are in the DataFrame
    if col1 not in df.columns or col2 not in df.columns:
        raise ValueError(f"Columns {col1} and/or {col2} are not in the DataFrame")
    
    # Standardize the specified columns
    scaler = StandardScaler()
    standardized_cols = scaler.fit_transform(df[[col1, col2]])
    
    # Calculate the absolute differences between the standardized columns
    differences = abs(standardized_cols[:, 0] - standardized_cols[:, 1])
    
    # Find the indices of the N largest differences
    largest_indices = heapq.nlargest(N, range(len(differences)), key=lambda i: differences[i])
    
    return largest_indices

# Example usage:
if __name__ == "__main__":
    df1 = pd.DataFrame({
        'col1': [99, 86, 90, 70, 86, 95, 56, 98, 80, 81, 1, 2],
        'col2': [21, 11, 21, 1, 26, 40, 4, 50, 34, 37, 3, 4]
    })
    indices1 = task_func(df1, 'col1', 'col2', N=6)
    print(indices1)  # Output: [3, 1, 11, 10, 7, 0]

    df2 = pd.DataFrame({
        'a': [1, 2, 3, 4],
        'b': [1, 2, 3, 5]
    })
    indices2 = task_func(df2, 'a', 'b')
    print(indices2)  # Output: [2, 3, 0, 1]