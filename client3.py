import socket
import threading
import time
import os

def send_heartbeat(sock, server_address):
    while True:
        sock.sendto(b"HEARTBEAT", server_address)
        time.sleep(2)

def receive_and_execute(sock):
    while True:
        data, _ = sock.recvfrom(1024)
        cmd = data.decode().strip()
        if cmd == "exit 0":
            print("Received exit command. Shutting down.")
            break
        print(f"Executing command: {cmd}")
        # Execute command and print output
        output = os.popen(cmd).read()
        print(f"Output:\n{output}")


client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = ('127.0.0.1', 2001)

threading.Thread(target=send_heartbeat, args=(client_socket, server_address), daemon=True).start()
receive_and_execute(client_socket)