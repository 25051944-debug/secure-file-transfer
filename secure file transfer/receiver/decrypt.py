from cryptography.fernet import Fernet

with open("../shared/secret.key", "rb") as key_file:
    key = key_file.read()

cipher = Fernet(key)

with open("received/encrypted_received.enc", "rb") as encrypted_file:
    encrypted_data = encrypted_file.read()

decrypted_data = cipher.decrypt(encrypted_data)
with open("received/decrypted_output.txt", "wb") as output_file:
    output_file.write(decrypted_data)

print("File decrypted successfully")