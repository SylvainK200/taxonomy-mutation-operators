import base64
from cryptography.fernet import Fernet, InvalidToken

def task_func(message, encryption_key):
    """
    Encrypts a message with a symmetric encryption key using Fernet encryption, and then encode the 
    encrypted message using base64.

    Parameters:
    message (str): The message to be encrypted and encoded.
    encryption_key (str): The key used for symmetric encryption. It should be a string, which will 
                          be encoded to bytes, then URL-safe base64 encoded to conform to the requirements 
                          for Fernet (32 bytes after encoding).

    Returns:
    str: The base64 encoded encrypted message. The message is first encrypted using Fernet encryption, 
         then the result is base64 encoded.
    """
    # Ensure the encryption key is 32 bytes long after base64 encoding
    if len(encryption_key) != 32:
        raise ValueError("Encryption key must be 32 characters long.")

    # Convert the encryption key to bytes and base64 encode it
    key_bytes = encryption_key.encode('utf-8')
    fernet_key = base64.urlsafe_b64encode(key_bytes)

    # Create a Fernet object with the encoded key
    fernet = Fernet(fernet_key)

    # Encrypt the message
    encrypted_message = fernet.encrypt(message.encode('utf-8'))

    # Base64 encode the encrypted message
    encoded_encrypted_message = base64.urlsafe_b64encode(encrypted_message)

    # Return the result as a string
    return encoded_encrypted_message.decode('utf-8')

# Example usage
# encrypted_message = task_func('Hello, World!', '01234567890123456789012345678901')
# print(encrypted_message)