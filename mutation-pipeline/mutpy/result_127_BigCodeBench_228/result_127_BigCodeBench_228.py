import pandas as pd
def task_func(df, dct):
    # Check if the input is a DataFrame
    if not isinstance(df, pd.DataFrame):
        raise ValueError("Input must be a pandas DataFrame.")
    
    # Replace values in the DataFrame using the provided dictionary
    df_replaced = df.replace(dct)
    
    # Calculate the Pearson correlation coefficient matrix
    correlation_matrix = df_replaced.corr(method='pearson')
    
    return correlation_matrix

# Example usage
if __name__ == "__main__":
    df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
    dct = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
    correlation_matrix = task_func(df, dct)
    print(correlation_matrix)