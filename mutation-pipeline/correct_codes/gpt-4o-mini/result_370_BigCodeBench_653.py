import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def task_func(dataframe, target_value='332'):
    """
    Searches a given DataFrame for occurrences of a specified target value and visualizes these occurrences using a heatmap.

    Parameters:
    - dataframe (pd.DataFrame): The input DataFrame to search.
    - target_value (str, optional): The value to search for in the DataFrame. Defaults to '332'.

    Returns:
    - tuple: A tuple containing:
        - pd.DataFrame: A DataFrame with Boolean values indicating the presence of the target value in the input DataFrame.
        - matplotlib.axes._axes.Axes: The Axes object of the heatmap.
    """
    # Create a boolean mask where the target value is found
    mask = dataframe == target_value

    # Plot the heatmap
    plt.figure(figsize=(10, 6))
    ax = sns.heatmap(mask, cmap='viridis', cbar=False, linewidths=0.5, linecolor='gray')
    plt.title(f"Occurrences of '{target_value}' in DataFrame")
    plt.xlabel("Columns")
    plt.ylabel("Index")
    plt.xticks(rotation=45)
    plt.yticks(rotation=0)
    plt.tight_layout()

    # Return the mask and the Axes object
    return mask, ax

# Example usage
if __name__ == "__main__":
    df = pd.DataFrame({
        'Column1': ['0', 'a', '332', '33'],
        'Column2': ['1', 'bb', '33', '22'],
        'Column3': ['2', 'ccc', '2', '332']
    })
    mask, ax = task_func(df, '332')
    plt.show()