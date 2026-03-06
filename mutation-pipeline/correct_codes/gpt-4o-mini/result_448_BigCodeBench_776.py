import pandas as pd
from sklearn.linear_model import LinearRegression

def task_func(file_path, output_path=None, sort_key='title', linear_regression=False, x_column=None, y_column=None):
    try:
        # Read the CSV file into a DataFrame
        df = pd.read_csv(file_path)
        
        # Check if sort_key exists in the DataFrame
        if sort_key not in df.columns:
            raise ValueError(f"Sort key '{sort_key}' does not exist in the dataframe.")
        
        # Sort the DataFrame by the specified sort_key
        sorted_df = df.sort_values(by=sort_key)
        
        # Save the sorted DataFrame to a CSV file if output_path is provided
        if output_path:
            sorted_df.to_csv(output_path, index=False)
            return output_path
        
        # If linear_regression is True, fit a linear regression model
        if linear_regression:
            # Check if x_column and y_column exist in the DataFrame
            if x_column not in df.columns or y_column not in df.columns:
                raise ValueError("Specified columns for linear regression do not exist in the dataframe.")
            
            # Prepare the data for linear regression
            X = df[[x_column]].values
            y = df[y_column].values
            
            # Fit the linear regression model
            model = LinearRegression()
            model.fit(X, y)
            
            return model
        
        # Return the sorted DataFrame if no output_path is provided and linear_regression is False
        return sorted_df
    
    except Exception as e:
        raise Exception(f"An error occurred: {e}")

# Example usage:
# model = task_func('data.csv', sort_key='title', linear_regression=True, x_column='age', y_column='salary')