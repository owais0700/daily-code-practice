"""
Day 1 (2026-12-23) — Valid Parentheses

Problem:
    Given a string containing only () [] {}, decide whether the
    brackets are correctly matched and nested.

Examples:
    "()[]{}"  -> True
    "(]"      -> False   (wrong closing type)
    "([)]"    -> False   (crossed nesting)
    "{[()]}"  -> True

Approach (stack):
    A stack is perfect here because the LAST bracket opened must be
    the FIRST one closed (last in, first out).

    - Opening bracket -> push it onto the stack.
    - Closing bracket -> the top of the stack must be its matching
      opener; if not (or the stack is empty), the string is invalid.
    - At the end, the stack must be empty — anything left over was
      never closed.

    Time:  O(n) — one pass
    Space: O(n) — worst case, all opening brackets
"""


def is_valid(s):
    # Map each closing bracket to the opener it needs.
    matching_opener = {")": "(", "]": "[", "}": "{"}
    stack = []

    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in matching_opener:
            if not stack or stack.pop() != matching_opener[char]:
                return False
        # Any other character is ignored by this simple version.

    return len(stack) == 0


if __name__ == "__main__":
    # Self-checks
    assert is_valid("()") is True
    assert is_valid("()[]{}") is True
    assert is_valid("(]") is False
    assert is_valid("([)]") is False
    assert is_valid("{[()]}") is True
    assert is_valid("(") is False
    assert is_valid("") is True
    print("is_valid: all checks passed")
    print("Example:", is_valid("{[()]}"))
