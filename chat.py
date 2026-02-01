import socket
import threading

# Server Code
def handle_client(client_socket, client_address):
    print(f"[NEW CONNECTION] {client_address} connected.")
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
            print(f"[{client_address}] {message}")
            broadcast(message, client_socket)
        except:
            break
    print(f"[DISCONNECTED] {client_address} disconnected.")
    client_socket.close()

def broadcast(message, sender_socket=None):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message.encode('utf-8'))
            except:
                client.close()
                clients.remove(client)

def send_server_messages():
    while True:
        message = input()
        broadcast(f"[SERVER] {message}")

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"[LISTENING] Server is listening on {HOST}:{PORT}")

    threading.Thread(target=send_server_messages, daemon=True).start()

    while True:
        client_socket, client_address = server.accept()
        clients.append(client_socket)
        thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
        thread.start()

# Client Code
def receive_messages(client_socket):
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
            print(message)
        except:
            print("[ERROR] Connection lost.")
            break

def start_client():
    print("Client name/handle: ")
    client_name = input().strip()
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    receive_thread = threading.Thread(target=receive_messages, args=(client,))
    receive_thread.start()

    while True:
        message = input()
        client.send(f"[{client_name}] {message}".encode('utf-8'))
    
    client.close()

# Configuration
HOST = '127.0.0.1'
PORT = 5555
clients = []

if __name__ == "__main__":
    choice = input("Start server or client? (s/c): ").strip().lower()
    if choice == 's':
        start_server()
    elif choice == 'c':
        start_client()