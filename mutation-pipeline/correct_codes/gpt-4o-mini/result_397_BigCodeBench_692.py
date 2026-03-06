import math
import pandas as pd

def task_func(tuples_list):
    # Apply math.sin to each element in each tuple
    sin_values = [[math.sin(value) for value in tup] for tup in tuples_list]
    
    # Create a DataFrame from the list of lists
    df = pd.DataFrame(sin_values)
    
    return df

# Example usage
df = task_func([(1, 2, 3, 4), (5, 6, 7, 8), (9, 10, 11, 12)])
print(df)