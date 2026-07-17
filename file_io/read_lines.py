'''
# Write a function read_lines(filename) 
# that opens a file and returns a list of all lines (stripped of \n).
'''
from pathlib import Path

def read_lines(filename):
    try:
        with open(filename,'r') as file:
            for line in file:
                print(line.rstrip('\n'))
    except FileNotFoundError:
        print(f"File Not found: {filename}")
    except OSError as e:
        print(f"Error reading file: {e}")
        return[]

file_path = Path(__file__).parent.parent/"README.md"
read_lines(file_path)