# 8. Exceptions

# Write parse_int(text: str) -> int | None that converts text to a number, but returns None instead of crashing when the text isn't a number. Test it with "42", "abc", and "".

def parse_int(text: str) -> int | None:
    try:
        return int(text)
    except ValueError:
        return None

print(parse_int("42"))    # 42
print(parse_int("abc"))   # None
print(parse_int(""))      # None