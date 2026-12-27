import os


def greet(name: str) -> str:
    """Return a greeting for the given name."""
    return f"Hello, {name}!"


def delete_file_from_input() -> None:
    """Ask the user for a file path and delete that file, with no checks."""
    path = input("File to delete: ")
    os.remove(path)
