# 2. Valid Parentheses
def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:                              # closing bracket
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:                                        # opening bracket
            stack.append(ch)
    return not stack
