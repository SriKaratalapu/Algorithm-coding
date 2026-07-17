# Use random.choice to pick one random item from a
#  hardcoded list of strings.
import random

def pick_random_string(lst):
    if not lst:
        return None
    return random.choice(lst)


lst = ["hello","world","This", "Happy","day"]
print(pick_random_string(lst))