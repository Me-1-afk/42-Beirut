import sys
import typing

def open_file(file_name: str, mode: str = "r") -> typing.IO[str] | None:

    try:
        return open(file_name, mode)

    except OSError as error:
        print(f"[STDERR] Error opening file '{file_name}': {error}", file=sys.stderr)
        return None


def ft_stream_management() -> None:

    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>", file=sys.stderr)
        return

    print("=== Cyber Archives Recovery & Preservation ===")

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
        print(f"[STDERR] Error reading file '{path}': {error}", file=sys.stderr)
        return
    
    finally:
        file.close()
        print(f"File '{path}' closed.\n")

    print("Transform data:")

    new_content = content.replace("\n", "#\n")
    if content != "" and content[-1] != "\n":
        new_content += "#"
    print("---\n")
    print(new_content, end="")
    if new_content == "" or new_content[-1] != "\n":
        print()
    print("\n---")

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    new_path = sys.stdin.readline()

    if new_path and new_path[-1] == "\n":
        new_path = new_path[:-1]

    if new_path == "":
        print("Not saving data.")
        return

    print(f"Saving data to '{new_path}'")

    file = open_file(new_path, "w")
    if file is None:
        print("Data not saved")
        return
    
    try:
        try:
            file.write(new_content)
            file.flush()
        finally:
            file.close()
    except OSError as error:
        print(f"[STDERR] Error writing file '{new_path}': {error}",
              file=sys.stderr)
        print("Data not saved")
        return
    
    print(f"File '{new_path}' closed.")


if __name__ == "__main__":
    ft_stream_management()
