
# Write a function read_from_offset(filename, offset) 
# that opens a file, seeks to offset, and returns the 
# remaining lines plus the new end offset.
from pathlib import Path

def read_from_offset(filename,offset):

    try:
        with open(filename,'rb') as file:
            file.seek(0,2)
            end_file = file.tell()

            file.seek(offset)
            current_position = file.tell()

            if current_position < end_file:
                content = file.read()
                new_offset = file.tell()
                print(f"New offset: {new_offset} \n {content}")
            else:
                print(f"Offset error end of file is { end_file} ")
    except FileNotFoundError:
        print(f"File not found {filename}")
    except OSError as e:
        print(f"Error reading the file : {e}")

file_path = Path(__file__).parent.parent / "README.md"

read_from_offset(file_path,1156)