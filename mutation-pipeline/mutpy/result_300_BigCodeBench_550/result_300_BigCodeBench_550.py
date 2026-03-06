from collections import Counter
import pandas as pd

def task_func(list_of_menuitems):
    # Flatten the nested list of menu items
    flattened_list = [item for sublist in list_of_menuitems for item in sublist]
    
    # Count the occurrences of each menu item
    item_counts = Counter(flattened_list)
    
    # Create a DataFrame from the counted items
    df = pd.DataFrame.from_dict(item_counts, orient='index', columns=['Count'])
    
    # Set the index name
    df.index.name = 'MenuItem'
    
    return df

# Example usage
result = task_func([['Pizza', 'Burger'], ['Pizza', 'Coke'], ['Pasta', 'Coke']])
print(result)