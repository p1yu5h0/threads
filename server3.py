#Question 3: Execute these commands on client side and stop when client hits exit code 0 3 hrs were given 

#client code will change from ques 2
#server code is same

import socket
import threading

def command_sender(sock, client_addr):
    while True:
        cmd = input("Enter command to send: ")
        sock.sendto(cmd.encode(), client_addr)

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(('127.0.0.1', 2001))

print("Waiting for heartbeat from client...")
client_address = None

while client_address is None:
    data, addr = server_socket.recvfrom(1024)
    if data.decode() == "HEARTBEAT":
        client_address = addr
        print(f"Heartbeat received from {client_address}")

threading.Thread(target=command_sender, args=(server_socket, client_address), daemon=True).start()

while True:
    data, addr = server_socket.recvfrom(1024)
    if data.decode() == "HEARTBEAT":
        print(f"Heartbeat received from {addr}")
