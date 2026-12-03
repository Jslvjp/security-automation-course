import socket
from datetime import datetime

# Define the server address and port
HOST = "127.0.0.1"
PORT = 5000


def main():
    print(f"Timestamp: {datetime.now()}")

    try:
        # Create a TCP socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:

            # Connect to the server
            client.settimeout(10)
            client.connect((HOST, PORT))
            print(f"Successfully connected to {HOST}:{PORT}")

            while True:
                # Ask the user to enter a message
                message = input("Enter a message (or 'exit' to quit): ")

                if not message.strip():
                    continue

                # Send the message to the server
                client.sendall(message.encode("utf-8"))

                # Receive the server's response
                response = client.recv(1024)

                if not response:
                    print("Server disconnected.")
                    break

                print(f"Server response: {response.decode('utf-8')}")

                # Exit the loop when requested
                if message.lower() == "exit":
                    break

        print("Client disconnected successfully.")

    except ConnectionRefusedError:
        print("Connection failed: The server is not running.")

    except TimeoutError:
        print("Connection timed out.")

    except OSError as error:
        print(f"Socket error: {error}")

    except KeyboardInterrupt:
        print("\nClient stopped by user.")


if __name__ == "__main__":
    main()