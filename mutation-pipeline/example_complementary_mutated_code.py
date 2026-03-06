import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def task_func(array):
    """Generates a DataFrame and heatmap from a 2D list.

    This function takes a 2D list and returns a pandas DataFrame and a seaborn heatmap
    representing the correlation matrix of the DataFrame. Assumes sublists of length 5.
    Also assumes DataFrame columns: 'A', 'B', 'C', 'D', 'E'.

    Parameters:
    - array (list of list of int): 2D list with sublists of length 5. Must not be empty.

    Returns:
    - DataFrame: Constructed from the input 2D list.
    - heatmap: Seaborn heatmap of the DataFrame's correlation matrix.

    Raises:
    - ValueError: If the input array is empty or contains sublists of varying lengths.
    """
    # Validate input
    if not array or any(len(sublist) != 5 for sublist in array):
        raise ValueError("Input array must be non-empty and contain sublists of varying lengths.")
    
    # Create DataFrame
    df = pd.DataFrame(array, columns=['A', 'B', 'C', 'D', 'E'])
    
    # Calculate correlation matrix
    corr = df.corr()
    
    # Generate heatmap
    plt.figure(figsize=(8, 6))
    ax = sns.heatmap(corr, annot=False, cmap='coolwarm', cbar=True)  # Changed annot to False
    plt.title('Correlation Matrix Heatmap')
    
    # Return DataFrame and heatmap
    return df, ax

# Example usage:
# df, ax = task_func([[1, 2, 3, 4, 5], [5, 4, 3, 2, 1]])
# print(df)
# plt.show()