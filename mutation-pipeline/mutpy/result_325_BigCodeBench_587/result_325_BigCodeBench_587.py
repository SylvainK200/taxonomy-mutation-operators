import rsa
import os
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from base64 import b64encode

def task_func(file_path):
    # Generate RSA keys
    (pub_key, priv_key) = rsa.newkeys(2048)

    # Generate a random AES key
    aes_key = os.urandom(32)  # 256-bit key for AES-256

    # Read the file content
    with open(file_path, 'rb') as f:
        file_data = f.read()

    # Pad the file data
    padder = padding.PKCS7(algorithms.AES.block_size).padder()
    padded_data = padder.update(file_data) + padder.finalize()

    # Encrypt the file data using AES
    iv = os.urandom(16)  # AES block size is 16 bytes
    cipher = Cipher(algorithms.AES(aes_key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    encrypted_data = encryptor.update(padded_data) + encryptor.finalize()

    # Encrypt the AES key using the RSA public key
    encrypted_aes_key = rsa.encrypt(aes_key, pub_key)

    # Save the encrypted file
    encrypted_file_path = file_path + '.encrypted'
    with open(encrypted_file_path, 'wb') as f:
        f.write(iv + encrypted_data)  # Prepend the IV for decryption

    # Save the encrypted AES key
    encrypted_key_file_path = file_path + '.key.encrypted'
    with open(encrypted_key_file_path, 'wb') as f:
        f.write(encrypted_aes_key)

    return pub_key, encrypted_file_path, encrypted_key_file_path

# Example usage
# pub_key, encrypted_file, encrypted_key_file = task_func('my_file.txt')