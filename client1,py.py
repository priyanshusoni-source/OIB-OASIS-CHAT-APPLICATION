import socket
import threading

# Server configuration (must match server)
HOST = 'localhost'
PORT = 12345

def receive_messages(client_socket):
    """Receive and print messages from the server in a separate thread."""
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
            print(message.strip())
        except:
            print("Disconnected from server.")
            break

def start_client():
    """Start the client."""
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        client.connect((HOST, PORT))
        print(f"Connected to server at {HOST}:{PORT}")
        
        # Start thread to receive messages
        receive_thread = threading.Thread(target=receive_messages, args=(client,))
        receive_thread.daemon = True  # Thread will close when main exits
        receive_thread.start()
        
        # Send messages in a loop
        while True:
            message = input("You: ")
            if message.lower() == 'quit':
                break
            client.send(message.encode('utf-8'))
    
    except Exception as e:
        print(f"Error connecting to server: {e}")
    finally:
        client.close()
        print("Disconnected.")

if __name__ == "__main__":
    start_client()