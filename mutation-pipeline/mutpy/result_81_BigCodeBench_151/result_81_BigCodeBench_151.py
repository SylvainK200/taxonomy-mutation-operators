import pandas as pd
from sklearn.preprocessing import MinMaxScaler
import matplotlib.pyplot as plt

def task_func(data_dict, data_keys):
    # Validate that the keys exist in the data_dict
    if not all(key in data_dict for key in data_keys):
        raise ValueError("Some keys in `data_keys` are not found in `data_dict`.")
    
    # Extract the data for the specified keys
    data_to_normalize = {key: data_dict[key] for key in data_keys}
    
    # Convert to DataFrame
    df = pd.DataFrame(data_to_normalize)
    
    # Apply MinMaxScaler
    scaler = MinMaxScaler()
    normalized_data = scaler.fit_transform(df)
    
    # Create a DataFrame for the normalized data
    normalized_df = pd.DataFrame(normalized_data, columns=data_keys)
    
    # Plot the normalized data
    ax = normalized_df.plot(kind='line', title='Normalized Data')
    plt.xlabel('Index')
    plt.ylabel('Normalized Value')
    plt.grid(True)
    
    # Return the normalized DataFrame and the Axes object
    return normalized_df, ax

# Example usage
if __name__ == "__main__":
    data_dict = {'A': [1, 2, 3], 'B': [4, 5, 6]}
    data_keys = ['A', 'B']
    normalized_df, ax = task_func(data_dict, data_keys)
    print(normalized_df.to_string(index=False))
    plt.show()