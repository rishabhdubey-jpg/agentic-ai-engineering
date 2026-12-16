# 6. Functions with type hints

# Write is_palindrome(text: str) -> bool that returns True if the text reads the same backwards (ignore upper/lower case). "Madam" → True, "Hello" → False.
# Hint: text[::-1] reverses a string, and .lower() handles the case.

def is_palindrome(text: str) -> bool:
    cleaned = text.lower()
    return cleaned == cleaned[::-1]

print(is_palindrome("Madam"))   # True
print(is_palindrome("Hello"))   # False