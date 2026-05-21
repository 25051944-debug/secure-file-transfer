from cryptography.fernet import Fernet

# Load secret key
with open("../shared/secret.key", "rb") as key_file:
    key = key_file.read()

cipher = Fernet(key)

# Read original file
with open("sample.txt", "rb") as file:
    original_data = file.read()

# Encrypt data
encrypted_data = cipher.encrypt(original_data)

# Save encrypted file
with open("encrypted_file.enc", "wb") as encrypted_file:
    encrypted_file.write(encrypted_data)

print("File encrypted successfully")