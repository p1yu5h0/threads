#Question 2: Send a heartbeat from client side and server will send commands to client entered and 
# Queued Manually Threading Concept used in this Question
import socket 
import threading

def command_sender(sock, client_addr):
    while True:
        cmd = input("Enter command to send: ")
        sock.sendto(cmd.encode(), client_addr)


server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(('127.0.0.1', 2001))

print('waiting for heartbeat from client')
client_address = None

while client_address is None:
    data, address = server_socket.recvfrom(1024)
    if data.decode() == "HEARTBEAT":
        client_address = address
        print(f"Heartbeat received from {client_address}")

## after getting client address you can start the thread
thread = threading.Thread(target=command_sender, args = (server_socket, client_address))
thread.daemon = True
thread.start()

print("You can now enter commands to send to the client.")


# keep sender alive to keep heartbeat ready
while True:
    data, addr = server_socket.recvfrom(1024)
    if data.decode() == "HEARTBEAT":
        # Optional: Confirm heartbeat
        print(f"Heartbeat received again from {addr}")
