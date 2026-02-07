def parse_command(command):
    if "chrome" in command:
        return "OPEN_CHROME"
    elif "time" in command:
        return "SHOW_TIME"
    elif "exit" in command:
        return "EXIT"
    else:
        return "UNKNOWN"
