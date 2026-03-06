import bisect
import random

def task_func(num, list_length=5, min_value=0, max_value=0):
    # Generate a list of random integers
    random_list = [random.randint(min_value, max_value) for _ in range(list_length)]
    
    # Sort the list
    random_list.sort()
    
    # Create a copy of the sorted list to insert the number
    new_list = random_list.copy()
    
    # Insert the number into the sorted list
    bisect.insort(new_list, num)
    
    # Return the original sorted list and the new list with the inserted number
    return random_list, new_list

# Example usage
random.seed(0)
print(task_func(4, 5, 100, 100))  # ([100, 100, 100, 100, 100], [4, 100, 100, 100, 100, 100])
print(task_func(15, 0, 10, 20))   # ([], [15])