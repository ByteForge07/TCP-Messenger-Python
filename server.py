#importing socket (for creating endpoint sockets)
#importing threading (for independent execution threads)
import socket
import threading

#importing host & port value
HOST='127.0.0.1'
PORT=5000


#Event used to coordinate shutdown
stop_event=threading.Event()




def receive_messages(client_socket):
    """
    Creating the function for receiving messages continuously

    Getting the data from client, decoding it using UTF-8, and check even client
    sent any messages or not or left the chat

    Handling OSError for connection interruptions
    """
    while not stop_event.is_set():
        try :
            data = client_socket.recv(1024)
            if not data :
                print('Client disconnected !')
                stop_event.set()
                break
            message=data.decode('utf-8')
            if message.strip()== '/quit' :
                print('Client has left the chat !')
                stop_event.set()
                break
            print(f'Client : {message}')

        #for popup connection failures due to OSError :
        except OSError:
            stop_event.set()
            break



def main():
    """
    Main function responsible for initializing and managing the TCP server.

    Creates the server socket using IPv4 and TCP, binds it to the
    specified host and port, and listens for incoming connection requests.

    Accepts a client connection and obtains the connected client's socket.

    Creates a separate receiving thread to handle incoming messages,
    while the main thread handles outgoing messages.

    Manages keyboard interruptions and socket-related errors.

    Finally, coordinates thread shutdown and closes the client and
    server sockets to release network resources.
    """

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

    #getting client 'None' value due to having no connection with the connection
    client_socket=None

    try :
        client_socket, client_address = server_socket.accept()
        print(f'Connected to : {client_address}')
        print('you can start chatting !')

        #creating a new thread object and defining the target
        receiver_thread=threading.Thread(

            # Referring to the method receiving messages and its arguments
            target=receive_messages,
            # Having a tuple as (client_socket , client_username )
            args=(client_socket,)
        )
        receiver_thread.start()
        # Main thread sends messages
        while not stop_event.is_set():
            message = input('Server :')
            if stop_event.is_set():
                break

            try :
                client_socket.sendall(
                    message.encode('utf-8')
                )

                if message.strip() == '/quit' :
                    stop_event.set()
                    break

            except OSError:
                print('Connection Lost !!')
                stop_event.set()
                break

    # for ctrl + c :
    except KeyboardInterrupt:
        print('Server interrupted !')

    finally :
        stop_event.set()
        if client_socket is not None :
            try :
                # SHUT=shutdown, RD=read, WR=write -> shutdown both reading and writing
                client_socket.shutdown(socket.SHUT_RDWR)
            except OSError :
                pass

            client_socket.close()
        server_socket.close()

        print('Server closed !')


if __name__ == '__main__':
    main()