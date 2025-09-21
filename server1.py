import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM);

server_host = '127.0.0.1'
server_port = 2001

server.bind((server_host, server_port))

data, address = server.recvfrom(1024)

print(data)

