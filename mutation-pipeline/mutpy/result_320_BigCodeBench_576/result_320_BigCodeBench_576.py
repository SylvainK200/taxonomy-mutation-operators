from random import shuffle, randint
import pandas as pd

def task_func(l, n_groups=5):
    # Step 1: Shuffle the list
    shuffle(l)
    
    # Step 2: Create a longer series by cycling through the shuffled list
    extended_list = l * n_groups
    
    # Step 3: Modify each element by moving a random number of characters from the start to the end
    modified_list = []
    for item in extended_list:
        if len(item) > 0:
            # Randomly select a number of characters to move
            n = randint(1, len(item))
            # Move the first n characters to the end
            modified_item = item[n:] + item[:n]
            modified_list.append(modified_item)
        else:
            modified_list.append(item)
    
    # Step 4: Return the modified list as a pandas Series
    return pd.Series(modified_list)

# Example usage
result = task_func(['ABC', 'DEF', 'GHI'])
print(result)