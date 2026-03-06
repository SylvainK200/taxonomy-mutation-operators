import pandas as pd
from sklearn.preprocessing import MinMaxScaler

def task_func(list_of_pairs):
    """
    Create a Pandas DataFrame from a list of pairs and normalize the data using MinMaxScaler.
    
    Parameters:
    list_of_pairs (list): A list of tuples, where the first element is the category and 
                          the second element is the value.
    
    Returns:
    DataFrame:  A pandas DataFrame containing the columns 'Category' and 'Value'.
                Category contains the the first elements of each tuple.
                Value contains the normalized values of each tuple.

    Raises:
        Exception: If the input array is empty.
        ValueError: If Values are not numeric.
    """
    if not list_of_pairs:
        raise Exception("The input array is empty.")
    
    # Extract categories and values
    categories, values = zip(*list_of_pairs)
    
    # Check if all values are numeric
    if not all(isinstance(value, (int, float)) for value in values):
        raise ValueError("Values must be numeric.")
    
    # Create DataFrame
    df = pd.DataFrame({'Category': categories, 'Value': values})
    
    # Normalize the 'Value' column
    scaler = MinMaxScaler()
    df['Value'] = scaler.fit_transform(df[['Value']])
    
    return df

# Example usage:
list_of_pairs = [('Fruits', 5), ('Vegetables', 9), ('Dairy', -1), ('Bakery', -2), ('Meat', 4)]
df = task_func(list_of_pairs)
print(df)

list_of_pairs = [('car', 3.2), ('bike', 0), ('train', -1), ('plane', -6.2), ('ship', 1234)]
df = task_func(list_of_pairs)
print(df)