import pandas as pd
from sklearn.preprocessing import LabelEncoder

def task_func(data):
    """
    Transforms categorical data into a numerical format suitable for machine learning algorithms using sklearn's
    LabelEncoder. This function generates a DataFrame that pairs original categorical values with their numerical
    encodings.

    Parameters:
    data (list): List of categorical data to be encoded.

    Returns:
    DataFrame: A DataFrame with columns 'Category' and 'Encoded', where 'Category' is the original data and 'Encoded'
    is the numerical representation.
    """
    # Initialize the LabelEncoder
    label_encoder = LabelEncoder()
    
    # Fit and transform the data
    encoded_data = label_encoder.fit_transform(data)
    
    # Create a DataFrame with the original and encoded data
    df = pd.DataFrame({'Category': data, 'Encoded': encoded_data})
    
    return df

# Example usage
df = task_func(['A', 'B', 'C', 'A', 'D', 'E', 'B', 'C'])
print(df.to_string(index=False))