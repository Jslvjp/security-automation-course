import socket
from datetime import datetime

# Define the server address and port
HOST = "127.0.0.1"
PORT = 5000


def main():
    print(f"Timestamp: {datetime.now()}")

    try:
        # Create a TCP socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:

            # Bind the socket to the local address and port
            server.bind((HOST, PORT))

            # Listen for incoming connections
            server.listen(1)
            print(f"Server listening on {HOST}:{PORT}")
            print("Waiting for client connection...")

            # Accept an incoming client connection
            connection, address = server.accept()

            with connection:
                print(f"Client connected: {address}")

                while True:
                    # Receive a message from the client
                    data = connection.recv(1024)

                    if not data:
                        print("Client disconnected.")
                        break

                    message = data.decode("utf-8")
                    print(f"Received from client: {message}")

                    # Handle a disconnection request
                    if message.lower() == "exit":
                        connection.sendall(b"Goodbye!")
                        print("Client requested disconnection.")
                        break

                    # Send a response to the client
                    response = f"Server received: {message}"
                    connection.sendall(response.encode("utf-8"))
                    print(f"Response sent: {response}")

        print("Server shut down successfully.")

    except OSError as error:
        print(f"Socket error: {error}")

    except KeyboardInterrupt:
        print("\nServer stopped by user.")


if __name__ == "__main__":
    main()