import pandas as pd
from sklearn.model_selection import train_test_split

def task_func(df, target_column, column_to_remove="c", test_size=0.2):
    # Convert input to DataFrame if it's a dictionary
    if isinstance(df, dict):
        df = pd.DataFrame(df)
    
    # Remove the specified column if it exists
    if column_to_remove in df.columns:
        df = df.drop(columns=[column_to_remove])
    
    # Separate features and target
    X = df.drop(columns=[target_column])
    y = df[target_column]
    
    # Split the data into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=42)
    
    return X_train, X_test, y_train, y_test

# Example usage
data = {
    'a': [1, 2, 3, 4],
    'b': [5, 6, 7, 8],
    'c': [9, 10, 11, 12],
    'target': [0, 1, 0, 1]
}
X_train, X_test, y_train, y_test = task_func(data, 'target')
print(X_train)
print(X_test)
print(y_train)
print(y_test)