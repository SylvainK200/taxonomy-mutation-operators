import random
import string
import base64
import zlib

def task_func(string_length=100):
    """
    Create a random string of a specified length with uppercase letters and digits, compress it with zlib, 
    and then encode the compressed string in base64.

    Parameters:
    - string_length (int, optional): The length of the random string to be generated. Default is 100.

    Returns:
    str: The compressed string in base64.
    """
    # Generate a random string of uppercase letters and digits
    random_string = ''.join(random.choices(string.ascii_uppercase + string.digits, k=string_length))
    
    # Compress the string using zlib
    compressed_data = zlib.compress(random_string.encode('utf-8'))
    
    # Encode the compressed data in base64
    base64_encoded_data = base64.b64encode(compressed_data)
    
    # Convert the base64 bytes to a string and return
    return base64_encoded_data.decode('utf-8')

# Example usage
if __name__ == "__main__":
    random.seed(1)
    compressed_string = task_func(50)
    print(compressed_string)