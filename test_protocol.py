import socket
import struct
from protocol import receive_message

sender, receiver = socket.socketpair()

payload = b'\xff\xfe\xfa'
length = len(payload)
header = struct.pack('!I', length)


try:
    sender.sendall(header + payload)
    receive_message(receiver)

except ValueError as e:
    assert str(e) == "Invalid UTF-8 message received !!"
    print("Error:", e)
    print("Invalid UTF-8 test passed!")

else:
    raise AssertionError("Invalid UTF-8 was accepted!")

finally:
    sender.close()
    receiver.close()