# Given a list of words (already split),
#  find the single most frequent word without using Counter.
# most_common() — just dict + a max scan.
from pathlib import Path
from collections import Counter
def most_common(filename):

    try:
        dct = {}
        lst = []
        with open(filename,'rb') as file:
            for content in file:
                line = content.decode().rstrip('\n')
                if line :
                    lst = lst + line.split()
        dct = dict(Counter(lst))
        sorted_dict = iter(sorted(dct.items(),key=lambda item: item[1], reverse=True))
        return next(sorted_dict)[0]
    except FileNotFoundError:
        print(f"File not found {filename}")
    
    except OSError as e:
        print(f"Error occured while reading the file {e}")


file_path = Path(__file__).parent.parent/"README.md"
print(most_common(file_path))