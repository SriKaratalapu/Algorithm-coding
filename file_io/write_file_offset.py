# Write a script that reads a file, prints its lines,
#  and writes the final tell() offset to a small 
# checkpoint file (e.g., checkpoint.txt).

from pathlib import Path


def print_offset(filename):

    try :
        with open(filename,'rb') as file:
            for line in file:
                print(line.decode().rstrip('\n'))
            offset = file.tell()
            with open('checkpoint.txt','w') as f:
                f.write(str(offset))
    except FileNotFoundError:
        print(f"File not found: {filename}")
    except OSError as e:
        print(f"Error reading the file: {e}")

file_path = Path(__file__).parent.parent / "README.md"
print_offset(file_path)

