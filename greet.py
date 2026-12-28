import os


def greet(name: str) -> str:
    """Return a greeting for the given name."""
    return f"Hello, {name}!"


def goodbye(name: str) -> str:
    """Return a goodbye for the given name."""
    return f"Goodbye, {name}!"


def delete_file_from_input() -> None:
    """Ask the user for a file path and delete that file, with no checks."""
    path = input("File to delete: ")
    os.remove(path)


def average(numbers: list[float]) -> float:
    """Return the mean of a list of numbers.

    Raises ValueError if the list is empty.
    """
    if not numbers:
        raise ValueError("average() needs at least one number")
    return sum(numbers) / len(numbers)
