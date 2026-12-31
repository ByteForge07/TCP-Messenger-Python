#importing socket (for creating endpoint sockets)
#importing threading (for independent execution threads)
#import two functions from protocol for sending and receiving messages
import socket
import threading
from protocol import send_message, receive_message

#importing host & port value
HOST='127.0.0.1'
PORT=5000


#Event used to coordinate shutdown
stop_event=threading.Event()




def receive_messages(client_socket):
    """
    Continuously receives messages from the connected client.

    Uses the protocol module to reconstruct incoming messages.
    Checks for client disconnection and the /quit command.

    Handles socket-related errors and invalid messages.
    Coordinates shutdown through stop_event.
    """
    while not stop_event.is_set():
        try :
            message=receive_message(client_socket)

            if message.strip()== '/quit' :
                print('Client has left the chat !')
                stop_event.set()
                break
            print(f'\nClient : {message}')
            print('Server :', end='', flush=True)

        # Handle socket-related connection failures
        except OSError:
            stop_event.set()
            break
        except ValueError as e:
            print(f"Invalid message: {e}")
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
    # Set the backlog for pending client connections
    server_socket.listen(5)

    #putting server on listen
    print(f'server is listening on {HOST} : {PORT}')

    # Initialize resources before establishing a client connection
    client_socket=None
    receiver_thread=None

    try :
        client_socket, client_address = server_socket.accept()
        print(f'Connected to : {client_address}')
        print('you can start chatting !')

        #creating a new thread object and defining the target
        receiver_thread=threading.Thread(

            # Referring to the method receiving messages and its arguments
            target=receive_messages,
            #  Passing client_socket as a single-element tuple
            args=(client_socket,)
        )
        receiver_thread.start()
        # Main thread sends messages
        while not stop_event.is_set():
            message = input('Server :')
            if stop_event.is_set():
                break

            try :
                send_message(client_socket, message)

                if message.strip() == '/quit' :
                    stop_event.set()
                    break

            except OSError:
                print('Connection Lost !!')
                stop_event.set()
                break

            except ValueError as e:
                print(e)
                continue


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

            if receiver_thread is not None and receiver_thread.ident is not None :
                receiver_thread.join()

            client_socket.close()
        server_socket.close()

        print('Server closed !')


if __name__ == '__main__':
    main()