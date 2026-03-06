import rsa
from cryptography.fernet import Fernet
from base64 import b64encode

def task_func(file_path):
    # Generate RSA keys
    (public_key, private_key) = rsa.newkeys(2048)

    # Generate a Fernet key
    fernet_key = Fernet.generate_key()
    fernet = Fernet(fernet_key)

    # Read the contents of the file
    with open(file_path, 'rb') as file:
        file_data = file.read()

    # Encrypt the file contents using the Fernet key
    encrypted_data = fernet.encrypt(file_data)

    # Encrypt the Fernet key using the RSA public key
    encrypted_fernet_key = rsa.encrypt(fernet_key, public_key)

    # Save the encrypted file contents
    encrypted_file_path = file_path + '.encrypted'
    with open(encrypted_file_path, 'wb') as encrypted_file:
        encrypted_file.write(encrypted_data)

    # Save the encrypted Fernet key
    encrypted_key_file_path = file_path + '_key.encrypted'
    with open(encrypted_key_file_path, 'wb') as encrypted_key_file:
        encrypted_key_file.write(encrypted_fernet_key)

    # Return the RSA public key, the filename of the encrypted file, and the filename of the encrypted key file
    return public_key, encrypted_file_path, encrypted_key_file_path

# Example usage:
# pub_key, encrypted_file, encrypted_key_file = task_func('my_file.txt')