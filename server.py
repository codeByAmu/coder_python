import socket

Server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
Server_socket.bind(("127.0.0.1",9000))

Server_socket.listen(1)

print("waiting for connection")

conn,addr = Server_socket.accept()

data = conn.recv(1024).decode()
print("message from client",data)

conn.send("message received:".encode())

conn.close()

Server_socket.close()