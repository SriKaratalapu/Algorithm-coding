# Given a raw text blob (not pre-split), 
# extract words (handle punctuation/case), 
# then return the top 10 most common using 
# Counter.most_common(10).
# Harder: do on a file too large to fit comfortably
#  in memory — process it line by line, updating one 
# running Counter, instead of loading the whole file 
# as one string.

import string
from collections import Counter
from pathlib import Path

def most_common_words(filename):

    try:
        lst = []
        with open(filename,'r') as file:
            for line in file:
                
                content = str.maketrans("","",
                                        string.punctuation)
                words = line.translate(content)
                lst.extend(words.lower().split())
        return Counter(lst).most_common(10)



    except FileNotFoundError:
        print(f"File not found {filename}")
    
    except OSError as e:
        print(f"Error occured while reading the file {e}")

path_file = Path(__file__).parent/"common_words.txt"
print(most_common_words(path_file))