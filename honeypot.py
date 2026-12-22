"""Local-only TCP honeypot learning demo.

Records connection time and source address. It does not collect credentials,
identify a person, or interact with the connecting device beyond a short banner.
"""
import csv
import socket
from datetime import datetime, timezone
from pathlib import Path

HOST = "127.0.0.1"  # Local computer only. Keep this setting for the demo.
PORT = 9001
LOG_FILE = Path("connections.csv")


def record_connection(ip, source_port):
    new_file = not LOG_FILE.exists()
    with LOG_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if new_file:
            writer.writerow(["timestamp_utc", "source_ip", "source_port"])
        writer.writerow([
            datetime.now(timezone.utc).isoformat(timespec="seconds"),
            ip,
            source_port,
        ])


def main():
    print("Local TCP honeypot demo")
    print(f"Listening on {HOST}:{PORT} (this computer only)")
    print(f"Connection metadata will be saved to {LOG_FILE.resolve()}")
    print("Press Ctrl+C to stop. No passwords are requested or stored.\n")

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind((HOST, PORT))
            server.listen()

            while True:
                connection, address = server.accept()
                with connection:
                    client_ip, source_port = address
                    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
                    print(f"[{timestamp}] Connection from {client_ip}:{source_port}")
                    record_connection(client_ip, source_port)
                    connection.sendall(
                        b"Training honeypot. No login is available. Connection recorded.\n"
                    )
    except KeyboardInterrupt:
        print("\nHoneypot stopped.")
    except OSError as error:
        print(f"Could not start or continue the honeypot: {error}")


if __name__ == "__main__":
    main()
