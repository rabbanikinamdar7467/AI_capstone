import os
import datetime
import webbrowser

def execute(action):
    if action == "OPEN_CHROME":
        webbrowser.open("https://www.google.com")
        return "Opened browser"

    elif action == "SHOW_TIME":
        return f"Current time: {datetime.datetime.now().strftime('%H:%M:%S')}"

    elif action == "EXIT":
        return "Exiting system"

    else:
        return "Unknown command"
