from collections import Counter
import itertools

def task_func(list_of_menuitems):
    # Flatten the nested list
    flattened_list = list(itertools.chain.from_iterable(list_of_menuitems))
    
    # Count the occurrences of each item
    item_counts = Counter(flattened_list)
    
    # Find the most common item
    most_common_item = item_counts.most_common(1)[0][0]
    
    return most_common_item

# Example usage
print(task_func([['Pizza', 'Burger'], ['Pizza', 'Coke'], ['Pasta', 'Coke']]))  # Output: 'Pizza'