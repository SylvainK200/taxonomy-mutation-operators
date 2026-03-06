import hashlib
import base64
import os

def task_func(filename, data, password):
    # Step 1: Derive a key from the password
    # Using SHA-256 to hash the password
    key = hashlib.sha256(password.encode()).digest()
    
    # Step 2: Encrypt the data
    # XOR each byte of data with the key, then encode with base64
    encrypted_bytes = bytes([b ^ key[i % len(key)] for i, b in enumerate(data.encode())])
    encrypted_data = base64.b64encode(encrypted_bytes).decode('utf-8')
    
    # Step 3: Write the encrypted data to the file
    # Ensure the directory exists
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    # Write the encrypted data to the file
    with open(filename, 'w') as file:
        file.write(encrypted_data)
    
    return encrypted_data

# Example usage
# print(task_func('test.txt', 'Hello, World!', 'password'))