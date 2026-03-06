from collections import Counter
from random import randint

def task_func(T1, RANGE=100):
    # Step 1: Convert elements in T1 to integers
    int_list = [int(num) for subtuple in T1 for num in subtuple]
    
    # Step 2: Calculate the sum of these integers
    total_sum = sum(int_list)
    
    # Step 3: Generate a list of random integers
    random_numbers = [randint(0, RANGE) for _ in range(total_sum)]
    
    # Step 4: Count the occurrences of each number
    counts = Counter(random_numbers)
    
    # Step 5: Return the Counter object
    return counts

# Example usage:
# import random
# random.seed(42)
# T1 = (('13', '17', '18', '21', '32'), ('07', '11', '13', '14', '28'), ('01', '05', '06', '08', '15', '16'))
# counts = task_func(T1)
# print(counts)