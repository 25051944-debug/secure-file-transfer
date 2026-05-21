import socket

HOST = '127.0.0.1'
PORT = 5001

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

with open("received/encrypted_received.enc", "wb") as file:
    while True:
        data = client.recv(4096)

        if not data:
            break

        file.write(data)

print("Encrypted file received successfully")

client.close()