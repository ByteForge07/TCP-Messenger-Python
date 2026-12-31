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
    Continuously receives and processes incoming messages from the server.

    Receives data through the connected TCP socket, decodes it using
    UTF-8, and displays the received messages in the terminal.

    Detects server disconnection and handles the '/quit' command
    to terminate communication.

    Handles socket-related errors and uses the shared stop_event
    to coordinate shutdown between threads.

    Args:
        client_socket (socket.socket): The connected TCP client socket.
    """

    while not stop_event.is_set():
        try :
            message=receive_message(client_socket)

            if message.strip()== '/quit' :
                print('Server closed the chat !')
                stop_event.set()
                break
            print(f'\nServer : {message}')
            print('Client :' , end='' , flush=True)

        #for popup connection failures due to OSError :
        except OSError:
            stop_event.set()
            break
        except ValueError as e :
            print(f'Invalid message : {e}')
            stop_event.set()
            break



def main():
    """
    Main function responsible for initializing and managing the TCP client.

    Creates the client socket using IPv4 and TCP and establishes
    a connection to the server using the specified host and port.

    Creates a separate receiving thread to handle incoming messages,
    while the main thread handles user input and outgoing messages.

    Handles connection refusal, keyboard interruptions, and
    socket-related communication errors.

    Finally, signals the threads to stop, shuts down the connection,
    and closes the client socket to release network resources.
    """

    client_socket=socket.socket(
        #using IPv4 address
        socket.AF_INET,
        #using TCP connection
        socket.SOCK_STREAM
    )
    receiver_thread = None
    try :
        # connecting to the server
        client_socket.connect((HOST, PORT))
        print('connected to the server')
        print('You can start chatting ')

        receiver_thread = threading.Thread(

        # Referring to the method receiving messages and its arguments
        target=receive_messages,
        # Passing client_socket as a single-element tuple
        args=(client_socket,)
        )
        receiver_thread.start()
        # Main thread sends messages
        while not stop_event.is_set():
            message = input('Client :')
            if stop_event.is_set():
                break

            try:
                send_message(client_socket, message)

                if message.strip() == '/quit':
                    stop_event.set()
                    break

            except OSError:
                print('Connection Lost !!')
                stop_event.set()
                break
            except ValueError as e :
                print(e)
                continue


    except ConnectionRefusedError :
        print('Cannot connect: Server is not running !')

    # for ctrl + c :
    except KeyboardInterrupt:
        print('Client interrupted !')

    finally:
        stop_event.set()

        try:
            # SHUT=shutdown, RD=read, WR=write -> shutdown both reading and writing
            client_socket.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass

        if receiver_thread is not None and receiver_thread.ident is not None :
            receiver_thread.join()

        client_socket.close()
        print('Client closed !')

if __name__ == '__main__':
    main()
