import sys
import typing


def open_file(file_name: str) -> typing.IO[str] | None:

    try:
        return open(file_name, "r")

    except OSError as error:
        print(f"Error opening file '{file_name}': {error}")
        return None



def ft_ancient_text() -> None:

    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return

    print("=== Cyber Archives Recovery ===")

    path = sys.argv[1]
    print(f"Accessing file '{path}'")

    file = open_file(path)
    if file is None:
        return

    try:
        content = file.read()
        print("---\n")
        print(content, end="")
        if content == "" or content[-1] != "\n":
            print()
        print("\n---")

    except OSError as error:
        print(f"Error reading file '{path}': {error}")
        return
    
    finally:
        file.close()
        print(f"File '{path}' closed.")


if __name__ == "__main__":
    ft_ancient_text()