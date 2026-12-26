import sys
import typing

def open_file(file_name: str, mode: str = "r") -> typing.IO[str] | None:

    try:
        return open(file_name, mode)

    except OSError as error:
        print(f"Error opening file '{file_name}': {error}")
        return None
    

def ft_archive_text() -> None:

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
        print(f"File '{path}' closed.\n")

    content = content.replace("\n", "#\n")

    print("Transform data")

    print("---\n")
    print(content, end="")
    if content == "" or content[-1] != "\n":
        print()
    print("\n---")

    new_path = input("Enter new file name (or empty): ")

    if new_path == "":
        print("Not saving data.")
        return

    print(f"Saving data to '{new_path}'")

    try:
        file = open(new_path, "w")
    except OSError as error:
        print(f"Error opening file '{new_path}': {error}")
        return

    try:
        file.write(content)
    except OSError as error:
        print(f"Error writing file '{new_path}': {error}")
        return

    finally:
        file.close()
        print(f"File '{new_path}' closed.")


if __name__ == "__main__":
    ft_archive_text()
