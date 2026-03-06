import random
import math
def task_func(LETTERS=[chr(i) for i in range(97, 123)]):
    # Initialize the dictionary to store the standard deviations
    sd_dict = {}
    
    # Iterate over each letter in the LETTERS list
    for letter in LETTERS:
        # Generate a random number of integers between 1 and 10
        num_integers = random.randint(1, 10)
        
        # Generate a list of random integers between 0 and 100
        random_integers = [random.randint(0, 100) for _ in range(num_integers)]
        
        # Calculate the mean of the list
        mean = sum(random_integers) / len(random_integers)
        
        # Calculate the variance
        variance = sum((x - mean) ** 2 for x in random_integers) / len(random_integers)
        
        # Calculate the standard deviation
        std_dev = math.sqrt(variance)
        
        # Store the standard deviation in the dictionary
        sd_dict[letter] = std_dev
    
    return sd_dict

# Example usage:
# random.seed(42)
# sd_dict = task_func()
# print(sd_dict)