
# ============================================================
# PROTOCOL.PY - COMPLETE TESTING REFERENCE
# ============================================================

# These tests verify the functionality of our communication
# protocol, including message framing, UTF-8 handling,
# size validation, fragmentation, and connection failures.


# ============================================================
# TEST 1 - BASIC ENGLISH MESSAGE
# ============================================================

# import socket
# from protocol import send_message, receive_message

# sender, receiver = socket.socketpair()

# try:
#     send_message(sender, "Hello")

#     received = receive_message(receiver)

#     print("Received:", received)

#     assert received == "Hello"

#     print("Basic English test passed!")

# finally:
#     sender.close()
#     receiver.close()


# ============================================================
# TEST 2 - PERSIAN UTF-8 MESSAGE
# ============================================================

# import socket
# from protocol import send_message, receive_message

# sender, receiver = socket.socketpair()

# original_message = "سلام، حالت چطوره؟"

# try:
#     send_message(sender, original_message)

#     received = receive_message(receiver)

#     print("Received:", received)

#     assert received == original_message

#     print("Persian UTF-8 test passed!")

# finally:
#     sender.close()
#     receiver.close()


# ============================================================
# TEST 3 - EMOJI MESSAGE
# ============================================================

# import socket
# from protocol import send_message, receive_message

# sender, receiver = socket.socketpair()

# original_message = "Hello 😊 🌳 🎉 🚀 ❤️"

# try:
#     send_message(sender, original_message)

#     received = receive_message(receiver)

#     print("Received:", received)

#     assert received == original_message

#     print("Emoji test passed!")

# finally:
#     sender.close()
#     receiver.close()


# ============================================================
# TEST 4 - MULTIPLE CONSECUTIVE MESSAGES
# ============================================================

# import socket
# from protocol import send_message, receive_message

# sender, receiver = socket.socketpair()

# messages = [
#     "Hello",
#     "How are you?",
#     "سلام خوبی؟",
#     "Goodbye 😊"
# ]

# try:
#     for message in messages:
#         send_message(sender, message)

#     for original_message in messages:
#         received = receive_message(receiver)

#         print("Received:", received)

#         assert received == original_message

#     print("Multiple messages test passed!")

# finally:
#     sender.close()
#     receiver.close()


# ============================================================
# TEST 5 - EMPTY MESSAGE
# ============================================================

# import socket
# from protocol import send_message, receive_message

# sender, receiver = socket.socketpair()

# original_message = ""

# try:
#     send_message(sender, original_message)

#     received = receive_message(receiver)

#     print("Received:", repr(received))

#     assert received == original_message

#     print("Empty message test passed!")

# finally:
#     sender.close()
#     receiver.close()


# ============================================================
# TEST 6 - OVERSIZED OUTGOING MESSAGE
# ============================================================

# import socket
# from protocol import send_message, MAX_MESSAGE_SIZE

# sender, receiver = socket.socketpair()

# original_message = "A" * (MAX_MESSAGE_SIZE + 1)

# try:
#     send_message(sender, original_message)

# except ValueError as e:
#     print("Error:", e)
#     print("Oversized outgoing message test passed!")

# else:
#     raise AssertionError("Oversized message was not rejected!")

# finally:
#     sender.close()
#     receiver.close()


# ============================================================
# TEST 7 - OVERSIZED INCOMING MESSAGE
# ============================================================

# import socket
# import struct
# from protocol import receive_message, MAX_MESSAGE_SIZE

# sender, receiver = socket.socketpair()

# length = MAX_MESSAGE_SIZE + 1
# header = struct.pack('!I', length)

# try:
#     sender.sendall(header)

#     receive_message(receiver)

# except ValueError as e:
#     print("Error:", e)
#     print("Oversized incoming message test passed!")

# else:
#     raise AssertionError("Invalid header was not rejected!")

# finally:
#     sender.close()
#     receiver.close()


# ============================================================
# TEST 8 - INVALID UTF-8 MESSAGE
# ============================================================

# import socket
# import struct
# from protocol import receive_message

# sender, receiver = socket.socketpair()

# payload = b'\xff\xfe\xfa'
# length = len(payload)
# header = struct.pack('!I', length)

# try:
#     sender.sendall(header + payload)

#     receive_message(receiver)

# except ValueError as e:
#     assert str(e) == "Invalid UTF-8 message received !!"

#     print("Error:", e)
#     print("Invalid UTF-8 test passed!")

# else:
#     raise AssertionError("Invalid UTF-8 was accepted!")

# finally:
#     sender.close()
#     receiver.close()


# ============================================================
# TEST 9 - FRAGMENTED HEADER
# ============================================================

# import socket
# import struct
# import threading
# import time
# from protocol import receive_message

# sender, receiver = socket.socketpair()

# payload = b"Hello"
# header = struct.pack('!I', len(payload))

# def send_fragmented():

#     sender.sendall(header[:2])

#     time.sleep(0.5)

#     sender.sendall(header[2:] + payload)

# sender_thread = None

# try:
#     receiver.settimeout(3)

#     sender_thread = threading.Thread(target=send_fragmented)
#     sender_thread.start()

#     received = receive_message(receiver)

#     assert received == "Hello"

#     print("Received:", received)
#     print("Fragmented header test passed!")

# finally:
#     if sender_thread is not None:
#         sender_thread.join()

#     sender.close()
#     receiver.close()


# ============================================================
# TEST 10 - FRAGMENTED PAYLOAD
# ============================================================

# import socket
# import struct
# import threading
# import time
# from protocol import receive_message

# sender, receiver = socket.socketpair()

# payload = b"HelloWorld"
# header = struct.pack('!I', len(payload))

# def send_fragmented():

#     sender.sendall(header)

#     sender.sendall(payload[:5])

#     time.sleep(0.5)

#     sender.sendall(payload[5:])

# sender_thread = None

# try:
#     receiver.settimeout(3)

#     sender_thread = threading.Thread(target=send_fragmented)
#     sender_thread.start()

#     received = receive_message(receiver)

#     assert received == "HelloWorld"

#     print("Received:", received)
#     print("Fragmented payload test passed!")

# finally:
#     if sender_thread is not None:
#         sender_thread.join()

#     sender.close()
#     receiver.close()


# ============================================================
# TEST 11 - UNEXPECTED DISCONNECTION
# ============================================================

# import socket
# import struct
# from protocol import receive_message

# sender, receiver = socket.socketpair()

# payload = b'Hello'
# header = struct.pack('!I', 10)

# try:
#     sender.sendall(header + payload)

#     sender.close()

#     receive_message(receiver)

# except ConnectionError as e:
#     print("Error:", e)
#     print("Unexpected disconnection test passed!")

# else:
#     raise AssertionError("Incomplete message was accepted!")

# finally:
#     sender.close()
#     receiver.close()


# ============================================================
# END OF PROTOCOL TESTING REFERENCE
# ============================================================
