#Write a function that reads a file and prints the 
# total number of lines and the total number of bytes.

from pathlib import Path

def total_lines_bytes(filename):
    try:
        with open(filename,'rb') as file:
            lines = file.readlines()
            file.seek(0,2)
            lines_count = len(lines)
            print(lines_count)
            total_bytes = file.tell()
            print(total_bytes)

    except FileNotFoundError:
        print(f"File not found: {filename}")
        return []
    
    except OSError as e:
        print(f"Error reading file: {e}")
        return []
    
file_path = Path(__file__).parent.parent / "README.md"
total_lines_bytes(file_path)