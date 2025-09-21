import socket
import threading
import time

def send_heartbeat(sock, server_address):
    while True:
        sock.sendto(b"HEARTBEAT", server_address)
        time.sleep(2)

def receive_commands(sock):
    while True:
        data, _ = sock.recvfrom(1024)
        print(f"Received command from server: {data.decode()}")

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = ('127.0.0.1', 2001)

threading.Thread(target=send_heartbeat, args=(client_socket, server_address), daemon=True).start()
receive_commands(client_socket)