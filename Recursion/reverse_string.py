# Write a recursive function to reverse a string.


def reverse_string(word):
    if not word:
        return ""
    return word[-1] + reverse_string(word[:-1])

word = 'hello'
print(reverse_string(word))