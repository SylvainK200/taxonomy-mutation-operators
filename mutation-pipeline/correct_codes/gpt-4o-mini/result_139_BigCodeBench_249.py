import pandas as pd
import random
from sklearn.model_selection import train_test_split

def task_func(n_data_points=10000, min_value=0.0, max_value=10.0, test_size=0.2):
    # Generate random floating-point numbers within the specified range
    random_values = [random.uniform(min_value, max_value) for _ in range(n_data_points)]
    
    # Truncate each value to 3 decimal places
    truncated_values = [round(value, 3) for value in random_values]
    
    # Create a DataFrame from the truncated values
    df = pd.DataFrame(truncated_values, columns=['Value'])
    
    # Split the data into train and test sets
    train_data, test_data = train_test_split(df, test_size=test_size, random_state=42)
    
    return train_data, test_data

# Example usage
if __name__ == "__main__":
    random.seed(0)
    train_data, test_data = task_func()
    print(train_data.shape[0])  # Should print 8000
    print(test_data.shape[0])   # Should print 2000

    random.seed(0)
    train_data, test_data = task_func(n_data_points=500, min_value=1.0, max_value=1.0, test_size=0.3)
    print(train_data.shape[0])  # Should print 350
    print(test_data.shape[0])   # Should print 150
    print(test_data.iloc[0]['Value'])  # Should print 1.0