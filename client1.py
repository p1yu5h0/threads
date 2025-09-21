import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

local_IP = '127.0.0.1'
local_port = 2001

# client.bind((local_IP, local_port))

hello = 'hello from client'

client.sendto(hello.encode(), (local_IP, local_port))


