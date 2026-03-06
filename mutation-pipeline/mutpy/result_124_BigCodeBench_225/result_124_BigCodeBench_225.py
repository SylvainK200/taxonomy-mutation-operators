import pandas as pd
import matplotlib.pyplot as plt

def task_func(df, dct, columns=None, plot_histograms=False):
    '''
    Replace values in a DataFrame with a dictionary mapping and optionally record histograms for specified columns.
    
    Parameters:
    df (DataFrame): The input DataFrame.
    dct (dict): A dictionary for replacing values in df.
    columns (list of str, optional): List of column names to plot histograms. If None, no histograms are plotted.
    plot_histograms (bool): If True, plots histograms for specified columns.

    Returns:
    DataFrame: The DataFrame with replaced values. The columns are in the format of 'col1', 'col2', etc.

    Raises:
    - ValueError: If input df is not a DataFrame.
    '''
    # Check if the input is a DataFrame
    if not isinstance(df, pd.DataFrame):
        raise ValueError("Input df must be a pandas DataFrame.")
    
    # Replace values in the DataFrame using the dictionary
    modified_df = df.replace(dct)
    
    # Plot histograms if required
    if plot_histograms and columns is not None:
        for column in columns:
            if column in modified_df.columns:
                plt.figure()
                modified_df[column].hist()
                plt.title(f'Histogram of {column}')
                plt.xlabel(column)
                plt.ylabel('Frequency')
                plt.show()
    
    return modified_df

# Example usage
if __name__ == "__main__":
    df = pd.DataFrame({'col1': [1, 2, 3, 4], 'col2': [5, 6, 7, 8], 'col3': [9, 10, 11, 12]})
    dct = {1: 'a', 2: 'b', 3: 'c', 4: 'd', 5: 'e', 6: 'f', 7: 'g', 8: 'h', 9: 'i', 10: 'j', 11: 'k', 12: 'l'}
    modified_df = task_func(df, dct, columns=['col1', 'col2'], plot_histograms=True)
    print(modified_df)