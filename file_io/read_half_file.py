# Write a function that reads the first half of a file,
#  remembers the offset with tell(), closes the file, 
# reopens it, seek()s to that offset, and reads the rest. 
# Confirm the combined output matches reading the whole 
# file at once.
from pathlib import Path

def read_half_file(filename):
    try:
        with open(filename,'rb') as file:
            read_half_file = (filename.stat().st_size)//2
            first_half = file.read(read_half_file)
            offset = file.tell()
            print(f"File offset for the first half:{offset}")
    
        with open(filename,'rb') as f:
            f.seek(offset)
            second_half = f.read()
            offset = f.tell()
            print(f"File offset for the first half:{offset}")

        combined = first_half + second_half
        with open(filename,'rb') as file:
            full_file = file.read()
        
        print(f"Match: { combined == full_file}")


    except FileNotFoundError :
        print(f"File not found {filename}")
    except OSError as e:
        print(f"Error occured while opening the file {e}")



file_path = Path(__file__).parent.parent / "README.md"
read_half_file(file_path)