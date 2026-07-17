# Read a file with one quote per line into a list, 
# then random.choice from that list.
import random
from pathlib import Path

def random_quote(filename):

    try:
        with open(filename,'rb') as file:
            quotes = []
            for line in file:
                quotes.append(line.decode("utf-8").strip())
            
            if not quotes:
                return None
            return random.choice(quotes)

    except FileNotFoundError:
        print(f"File not found {filename}")
    
    except OSError as e:

        print(f"Error occured while read the file {e}")
file_path = Path(__file__).parent / "quotes.txt"
print(random_quote(file_path))