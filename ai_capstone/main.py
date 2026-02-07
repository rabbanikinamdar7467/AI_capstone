from auth.face_auth import authenticate_face
from input.text_input import get_command
from dialog.rule_engine import parse_command
from executor.actions import execute
from ui.cli import show_message

def main():
    show_message("Starting system...")
    show_message("Authenticating user...")

    if not authenticate_face():
        show_message("Authentication failed. Access denied.")
        return

    show_message("Authentication successful.")

    while True:
        command = get_command()
        action = parse_command(command)
        result = execute(action)
        show_message(result)

        if action == "EXIT":
            break

if __name__ == "__main__":
    main()
