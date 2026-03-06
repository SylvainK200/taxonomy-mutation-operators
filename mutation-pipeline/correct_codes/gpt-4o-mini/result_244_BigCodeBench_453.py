import re
import string
from random import choice

def task_func(n, pattern):
    """
    Generates a random string of a specified length that conforms to a given regular expression pattern.
    The function repeatedly generates random strings, using both uppercase and lowercase ASCII letters,
    of the specified length until one matches the pattern.

    Parameters:
    n (int): The length of the string to be generated.
    pattern (str): A regular expression pattern the generated string must match, including start and end anchors.

    Returns:
    str: A randomly generated string that matches the specified pattern.
    """
    # Define the pool of characters to choose from
    characters = string.ascii_letters  # This includes both uppercase and lowercase letters

    while True:
        # Generate a random string of length n
        random_string = ''.join(choice(characters) for _ in range(n))
        
        # Check if the generated string matches the pattern
        if re.fullmatch(pattern, random_string):
            return random_string