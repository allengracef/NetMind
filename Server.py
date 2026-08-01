import socket
import threading
import sys

def receive_messages(conn):
    while True:
        try:
            message = conn.recv(1024).decode('utf-8')
            if not message:
                print("\n[Client disconnected]")
                break
            print(f"\n[Client]: {message}")
        except:
            print("\n[Connection lost]")
            break
        sys.exit()