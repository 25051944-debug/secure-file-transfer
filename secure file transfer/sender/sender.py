import socket

HOST = '127.0.0.1'
PORT = 5001

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Waiting for receiver connection...")

conn, addr = server.accept()
print(f"Connected to {addr}")

with open("encrypted_file.enc", "rb") as file:
    data = file.read()
    conn.sendall(data)

print("Encrypted file sent successfully")

conn.close()
server.close()