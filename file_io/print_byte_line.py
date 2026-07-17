# Use f.tell() right after opening a file, then after reading one line, then after reading a second line. Print the offset each time
#  get an intuition for how offsets grow with line length.

from pathlib import Path

def tell_line_bytes(filename):
    try : 
        with open(filename,'rb') as file:
            print(f"Initial Offset {file.tell()}")
            file.readline()
            print(f"Second offset {file.tell()}")
            file.readline()
            print(f"Thrid offset {file.tell()}")
            
    except FileNotFoundError:
        print(f"File not Found {filename}")
        return []
    except OSError as e:
        print(f"Error reading file {e}")
        return []


file_path = Path(__file__).parent.parent / "README.md"
tell_line_bytes(file_path)