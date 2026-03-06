def task_func(data_list, seed=0):
    import random
    import string
    import pandas as pd

    # Set the random seed for reproducibility
    random.seed(seed)

    # Prepare lists to store original and modified strings
    original_strings = []
    modified_strings = []

    # Process each string in the input list
    for original_string in data_list:
        # Split the string by commas and strip whitespace
        substrings = [s.strip() for s in original_string.split(',')]
        
        # If there are no substrings, skip to the next string
        if not substrings:
            continue
        
        # Choose a random substring index
        random_index = random.randint(0, len(substrings) - 1)
        
        # Get the selected substring
        selected_substring = substrings[random_index]
        
        # Generate a random string of the same length
        random_string = ''.join(random.choices(string.ascii_lowercase, k=len(selected_substring)))
        
        # Replace the selected substring with the random string
        substrings[random_index] = random_string
        
        # Join the substrings back into a modified string
        modified_string = ', '.join(substrings)
        
        # Append the original and modified strings to the lists
        original_strings.append(original_string)
        modified_strings.append(modified_string)

    # Create a DataFrame from the original and modified strings
    df = pd.DataFrame({
        'Original String': original_strings,
        'Modified String': modified_strings
    })

    return df