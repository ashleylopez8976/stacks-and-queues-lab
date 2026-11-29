def is_valid_parentheses(s: str) -> bool:
    """Return True if s contains only correctly balanced brackets."""
    stack = []
    matching_openers = {")": "(", "}": "{", "]": "["}

    for char in s:
        if char in "({[":
            stack.append(char)
        elif char in matching_openers:
            # Each closing bracket must match the most recent opener.
            if not stack or stack.pop() != matching_openers[char]:
                return False
        else:
            return False

    return len(stack) == 0