import socket

#importing host & port value
HOST='127.0.0.1'
PORT=5000

#creating socket endpoint object for client
client_socket=socket.socket(
    #using IPv4 address
    socket.AF_INET,
    #using TCP connection
    socket.SOCK_STREAM
)

#connecting to the server
client_socket.connect((HOST,PORT))
print('connected to the server ')

#sending a message to server
message =input('Enter your message :')
client_socket.sendall(message.encode('utf-8'))

#receiving a message from server
data =client_socket.recv(1024)
print('Server response :',data.decode('utf-8'))

#close the connection between server and client
client_socket.close()



