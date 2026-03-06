def task_func(
    file_path,
    attribute,
    INPUT_JSON={
        "type": "object",
        "properties": {
            "name": {"type": str},  
            "age": {"type": int},   
            "email": {"type": str}  
        },
        "required": ["name", "age", "email"]
    },
    EMAIL_REGEX=r"^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$"):
    
    # Check if the file exists
    if not os.path.exists(file_path):
        raise ValueError(f"The file at {file_path} does not exist.")
    
    # Load the JSON data
    with open(file_path, 'r') as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError:
            raise ValueError("The file does not contain valid JSON.")
    
    # Validate required fields
    for field in INPUT_JSON['required']:
        if field not in data:
            raise ValueError(f"Missing required field: {field}")
    
    # Validate field types
    for field, field_type in INPUT_JSON['properties'].items():
        if field in data and not isinstance(data[field], field_type['type']):
            raise ValueError(f"Field '{field}' is not of type {field_type['type'].__name__}.")
    
    # Validate email format
    if 'email' in data and not re.match(EMAIL_REGEX, data['email']):
        raise ValueError("The email format is invalid.")
    
    # Retrieve the specified attribute
    if attribute not in data:
        raise ValueError(f"The attribute '{attribute}' is not found in the JSON data.")
    
    return data[attribute]

# Example usage:
# result = task_func('/path/to/file.json', 'email')
# print(result)