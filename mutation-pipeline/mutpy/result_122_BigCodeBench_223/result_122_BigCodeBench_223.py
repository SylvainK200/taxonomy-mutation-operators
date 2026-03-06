import pandas as pd
from sklearn.preprocessing import LabelEncoder

def task_func(df, dct, columns=None):
    # Check if the input is a DataFrame
    if not isinstance(df, pd.DataFrame):
        raise ValueError("Input df must be a pandas DataFrame.")
    
    # Replace specified values in the DataFrame using the provided dictionary
    df.replace(dct, inplace=True)
    
    # Encode categorical columns
    if columns is None:
        # If no specific columns are provided, encode all object-type columns
        columns = df.select_dtypes(include=['object']).columns.tolist()
    
    label_encoders = {}
    for col in columns:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        label_encoders[col] = le  # Store the encoder if needed later
    
    # Standardize numerical columns
    numerical_cols = df.select_dtypes(include=['number']).columns
    for col in numerical_cols:
        mean = df[col].mean()
        std = df[col].std()
        if std != 0:  # Avoid division by zero
            df[col] = (df[col] - mean) / std
    
    return df

# Example usage
if __name__ == "__main__":
    df = pd.DataFrame({'col1': ['a', 'b', 'c'], 'col2': [1, 2, 3]})
    dct = {'a': 'x', 'b': 'y'}
    result = task_func(df, dct)
    print(result)