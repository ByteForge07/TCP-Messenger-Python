
from commands import handle_command

# Test 1 - Valid registration
assert handle_command("HELLO Alice", None) == ("OK", "Alice", False)

# Test 2 - Missing username
assert handle_command("HELLO", None) == ("ERR 101", None, False)

# Test 3 - Invalid username
assert handle_command("HELLO Alice Smith", None) == ("ERR 101", None, False)

# Test 4 - Message before registration
assert handle_command("MSG Hello", None) == ("ERR 102", None, False)

# Test 5 - Valid message
assert handle_command("MSG Hello everyone", "Alice") == ("OK", "Alice", False)

# Test 6 - Missing message
assert handle_command("MSG", "Alice") == ("ERR 400", "Alice", False)

# Test 7 - Ping
assert handle_command("PING", "Alice") == ("PONG", "Alice", False)

# Test 8 - Bye
assert handle_command("BYE", "Alice") == ("OK", "Alice", True)

# Test 9 - Unknown command
assert handle_command("HOLA", "Alice") == ("ERR 400", "Alice", False)

# Test 10 - Empty command
assert handle_command("", None) == ("ERR 400", None, False)

# Test 11 - Unexpected PING argument
assert handle_command("PING Hello", "Alice") == ("ERR 400", "Alice", False)

# Test 12 - Unexpected BYE argument
assert handle_command("BYE Alice", "Alice") == ("ERR 400", "Alice", False)

print("All 12 command tests passed!")