
#define the valid commands
VALID_COMMANDS = {"HELLO", "MSG", "PING", "BYE"}


def parse_command(command):

    # Remove surrounding whitespace and split once
    parts = command.strip().split(maxsplit=1)

    # Handle empty commands
    if not parts:
        return None, None

    # Extract the operation and convert it to uppercase
    operation = parts[0].upper()

    # Extract the argument if available
    argument = parts[1] if len(parts) > 1 else None

    # Return both values
    return operation, argument


def handle_command(command, username):
    operation, argument = parse_command(command)


    # Handle unknown or empty commands
    if operation not in VALID_COMMANDS:
        return 'ERR 400', username, False




    if operation in {"PING", "BYE"} and argument is not None:
        return 'ERR 400', username, False


    # Handle PING
    if operation == "PING":
        return 'PONG', username, False

    # Handle BYE
    if operation == "BYE":
        return 'OK', username, True

    if operation == "HELLO":

        # Check whether the username is missing
        if not argument or len(argument.split()) != 1:
            return 'ERR 101', username, False

        # Register the username
        return 'OK', argument, False

    if operation == "MSG":

        # Check whether the user is registered
        if username is None:
            return 'ERR 102', username, False



        if not argument:
            return 'ERR 400', username, False




        # Accept the message
        return 'OK', username, False
    return None


