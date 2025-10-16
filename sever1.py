import socket
import threading

# Server configuration
HOST = 'localhost'  # Change to '0.0.0.0' to allow external connections
PORT = 12345
clients = []  # List to keep track of connected clients

def broadcast_message(message, sender_socket=None):
    """Broadcast a message to all connected clients except the sender."""
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message.encode('utf-8'))
            except:
                # Remove disconnected client
                clients.remove(client)
                client.close()

def handle_client(client_socket, address):
    """Handle individual client connection."""
    print(f"New connection from {address}")
    clients.append(client_socket)
    
    # Send welcome message
    welcome_msg = f"Welcome to the chat! You are connected from {address[0]}:{address[1]}\n"
    broadcast_message(welcome_msg, client_socket)
    
    try:
        while True:
            # Receive message from client
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break  # Client disconnected
            
            # Broadcast the message with sender info
            full_msg = f"[{address[0]}:{address[1]}] {message}\n"
            print(full_msg.strip())  # Log on server
            broadcast_message(full_msg, client_socket)
    
    except Exception as e:
        print(f"Error handling client {address}: {e}")
    finally:
        # Clean up
        if client_socket in clients:
            clients.remove(client_socket)
        client_socket.close()
        disconnect_msg = f"{address[0]}:{address[1]} has left the chat.\n"
        broadcast_message(disconnect_msg)

def start_server():
    """Start the server."""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)  # Allow up to 5 queued connections
    
    print(f"Server listening on {HOST}:{PORT}")
    print("Waiting for clients...")
    
    while True:
        client_socket, address = server.accept()
        # Handle each client in a separate thread
        client_thread = threading.Thread(target=handle_client, args=(client_socket, address))
        client_thread.start()

if __name__ == "__main__":
    start_server()