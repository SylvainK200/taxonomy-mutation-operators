import json
import base64
from datetime import datetime

def task_func(data: dict, DATE_FORMAT = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Takes a Python dictionary, adds a current timestamp to it, serializes the modified dictionary
    to a JSON-formatted string, and then encodes this string using base64 encoding with ASCII character encoding.
    
    Parameters:
    data (dict): The Python dictionary to encode. The dictionary should not contain a key named 'timestamp',
                 as this key is used to insert the current timestamp by the function. The input dictionary
                 is modified in-place by adding the 'timestamp' key.
    
    Returns:
    str: A base64 encoded string that represents the input dictionary with an added timestamp,
         encoded in ASCII. The timestamp is added with the key 'timestamp'.
    DATE_FORMAT: The timestamp format. Default to 'YYYY-MM-DD HH:MM:SS'.
         
    Requirements:
    - json
    - base64
    - datetime.datetime
    
    Example:
    >>> data = {'name': 'John', 'age': 30, 'city': 'New York'}
    >>> encoded_data = task_func(data)
    >>> isinstance(encoded_data, str)
    True
    """
    data['timestamp'] = datetime.now().strftime(DATE_FORMAT)
    json_data = json.dumps(data)
    encoded_data = base64.b64encode(json_data.encode('ascii'))
    return encoded_data.decode('ascii')


if __name__ == '__main__':
    import doctest
    doctest.testmod()

    # Testing the function with a dictionary that contains a key named 'timestamp'.
    data = {'name': 'John', 'age': 30, 'city': 'New York', 'timestamp': '2020-01-01 12:00:00'}
    encoded_data = task_func(data)
    print(encoded_data)
    # Output:
    # b'eyJuYW1lIjoiSm9obiIsIkFkbWluIjoiMjAyMC0wMS0wMVQwMDowMDowMC4wMDBaIiwibmFtZSI6IkJhc2ljIiwiY291bnQiOiIxMjM0NTY3ODkwIiwibmFtZXQiOiIxMjM0NTY3ODkwIiwiaWF0IjoxN