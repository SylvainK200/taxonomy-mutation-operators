import heapq
import random

def task_func(k, list_length=5, min_value=0, max_value=100):
    """
    Find the k smallest numbers in a randomly generated list using heapq.

    Parameters:
    k (int): The number of smallest elements to find.
    list_length (int): The length of the randomly generated list of integers.
    min_value (int): The minimum value for randomly generated integers.
    max_value (int): The maximum value for randomly generated integers.

    Returns:
    tuple: A tuple containing two lists: 
        - list[int]: The randomly generated list of integers with the specified length.
        - list[int]: The k smallest numbers found using heapq.
    """
    # Generate a list of random integers
    rand_list = [random.randint(min_value, max_value) for _ in range(list_length)]
    
    # Find the k smallest numbers using heapq
    least_k = heapq.nsmallest(k, rand_list)
    
    return rand_list, least_k

# Example usage
if __name__ == "__main__":
    random.seed(0)
    rand_list, least_k = task_func(3)
    print("Random List:", rand_list)
    print("K Smallest Numbers:", least_k)