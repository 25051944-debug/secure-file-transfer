from cryptography.fernet import Fernet

# Generate encryption key
key = Fernet.generate_key()

# Save key to file
with open("secret.key", "wb") as key_file:
    key_file.write(key)

print("Secret key generated successfully")
