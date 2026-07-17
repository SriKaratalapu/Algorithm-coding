# Given a list of ints, count occurrences using a plain
#  dict (initialize keys manually, no .get() or defaultdict)
# Redo #1 using dict.get(key, 0) to simplify.
# Redo #1 using collections.Counter in one line.
# Redo #1 using collections.Counter in one line.

from collections import Counter

def count_int(lst):

    dct = {}

    for num in lst:
        if num not in dct:
            dct[num] = 1
        else:
            dct[num] += 1
    return dct


def get_count_int(lst):
    dct = {}

    for num in lst:
          dct[num] = dct.get(num,0) + 1
    return dct


def get_count_collections(lst):
    dct = Counter(lst)
    return dict(dct)

lst = [1,2,3,4,5,7,1,2,1,3,4,5]
print(count_int(lst))
print(get_count_int(lst))
print(get_count_collections(lst))