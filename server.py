import socket


#importing host & port value
HOST='127.0.0.1'
PORT=5000

#creating socket endpoint object for server
server_socket=socket.socket(
    #using IPv4 address
    socket.AF_INET,
    #using TCP connection
    socket.SOCK_STREAM
)

#combining host and port
server_socket.bind((HOST,PORT))
#creating the request queue with the maximum=5
server_socket.listen(5)

#putting server on listen
print(f'server is listening on {HOST} : {PORT}')

#accepting the request of client and connect
client_socket , client_address = server_socket.accept()
print(f'client connected {client_address}')

# getting a message from client and decoding it
data = client_socket.recv(1024)
print('Recieved : ', data.decode('utf-8'))

#sending a message to client and encode it
client_socket.sendall(
    "Hello my dear friend!".encode('utf-8')
)

#close the connection between server and client
server_socket.close()
client_socket.close()