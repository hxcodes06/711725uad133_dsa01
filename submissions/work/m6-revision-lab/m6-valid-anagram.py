from collections import Counter


def is_anagram(s, t):
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)


print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False