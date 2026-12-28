import socket
# For converting an integer to a fixed-size binary header
import struct

def send_message(client_socket,message):
    payload=message.encode('utf-8')
    length=len(payload)
    header=struct.pack('!I',length)
    packet=header + payload
    client_socket.sendall(packet)


def recv_exact(client_socket,num_bytes):
    data=b""
    while len(data) < num_bytes :
        remaining = num_bytes - len(data)
        chunk= client_socket.recv(remaining)
        if not chunk :
            raise ConnectionError("Connection closed unexpectedly !")
        data += chunk


