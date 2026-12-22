# 3. Valid Anagram
from collections import Counter
def is_anagram(s, t):
    return Counter(s) == Counter(t)
