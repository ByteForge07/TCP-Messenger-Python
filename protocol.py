# For converting an integer to a fixed-size binary header
import struct

# Maximum allowed message size (1 MiB)
MAX_MESSAGE_SIZE=1024*1024

def send_message(client_socket,message):

    #converting python strings into bytes
    payload=message.encode('utf-8')
    #calculating message bytes(notice: calculate the byte length, not the number of characters.)
    length=len(payload)
    #check if the length is too large or bigger than maximum
    if length > MAX_MESSAGE_SIZE:
        raise ValueError('Message is too large !!!')
    #converting the length into fixed-size 4-byte binary header
    header=struct.pack('!I',length)
    #combine the header and actual message and send it
    packet=header + payload
    client_socket.sendall(packet)

# receives exactly the requested number of bytes
def recv_exact(client_socket,num_bytes):
    #create empty bytes object that accumulates incoming data
    if num_bytes < 0:
        raise ValueError("num_bytes cannot be negative")
    data=b""

    #keep receiving until we have collected enough bytes
    while len(data) < num_bytes :
        #calculating the remained bytes to receive
        remaining = num_bytes - len(data)
        # receive up to the number of remaining bytes
        chunk= client_socket.recv(remaining)
        #the received bytes are empty ??
        if not chunk :
            raise ConnectionError("Connection closed unexpectedly !")

        # gather the chunks to collect the data
        data += chunk

    # return the data
    return data

#receiving the message function
def receive_message(client_socket):
    #get the number of the bytes(header)
    header=recv_exact(client_socket,4)
    #calculate the length
    length = struct.unpack('!I',header)[0]
    #check the size of the length, maybe someone else uses another client.py !!!
    if length > MAX_MESSAGE_SIZE:
        raise ValueError("Message is too large !!!")
    #get the message in byte form
    payload=recv_exact(client_socket,length)
    #get the message and return it
    try :
        message=payload.decode('utf-8')
    except UnicodeDecodeError:
        raise ValueError('Invalid UTF-8 message received !!')
    return message








