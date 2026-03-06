import base64
import datetime
import json


def task_func(data: dict, DATE_FORMAT="%Y-%m-%d %H:%M:%S") -> str:
    # Add the current timestamp to the dictionary
    current_timestamp = datetime.now().strftime(DATE_FORMAT)
    data['timestamp'] = current_timestamp
    
    # Serialize the dictionary to a JSON-formatted string
    json_string = json.dumps(data)
    
    # Encode the JSON string to bytes using ASCII encoding
    json_bytes = json_string.encode('ascii')
    
    # Encode the bytes to a base64 string
    base64_bytes = base64.b64encode(json_bytes)
    
    # Decode the base64 bytes back to a string using ASCII encoding
    base64_string = base64_bytes.decode('ascii')
    
    return base64_string