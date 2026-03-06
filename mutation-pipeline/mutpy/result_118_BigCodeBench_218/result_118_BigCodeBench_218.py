import pandas as pd
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# Constants
FEATURES = ['feature1', 'feature2', 'feature3', 'feature4', 'feature5']
TARGET = 'target'

def task_func(df, dict_mapping, plot_histogram=False):
    # Check if input is a DataFrame
    if not isinstance(df, pd.DataFrame):
        raise ValueError("Input must be a pandas DataFrame.")
    
    # Check if required columns are in the DataFrame
    required_columns = FEATURES + [TARGET]
    if not all(column in df.columns for column in required_columns):
        raise ValueError("DataFrame must contain the required FEATURES and TARGET columns.")
    
    # Replace values in the DataFrame according to dict_mapping
    df_replaced = df.replace(dict_mapping)
    
    # Standardize the specified features
    scaler = StandardScaler()
    df_replaced[FEATURES] = scaler.fit_transform(df_replaced[FEATURES])
    
    # Plot histogram of the target variable if requested
    ax = None
    if plot_histogram:
        ax = df_replaced[TARGET].plot.hist()
        plt.xlabel(TARGET)
        plt.title(f'Histogram of {TARGET}')
        plt.show()
    
    return df_replaced, ax

# Example usage
if __name__ == "__main__":
    df = pd.DataFrame({
        'feature1': [1, 2, 3],
        'feature2': [4, 5, 6],
        'feature3': [7, 8, 9],
        'feature4': [10, 11, 12],
        'feature5': [13, 14, 15],
        'target': [0, 1, 1]
    })
    dict_mapping = {1: 11, 0: 22}
    processed_df, ax = task_func(df, dict_mapping, plot_histogram=True)
    print(processed_df)