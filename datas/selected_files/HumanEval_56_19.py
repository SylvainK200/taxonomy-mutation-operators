

def correct_bracketing(brackets: str):
    """ brackets is a string of "<" and ">".
    return True if every opening bracket has a corresponding closing bracket.

    >>> correct_bracketing("<")
    False
    >>> correct_bracketing("<>")
    True
    >>> correct_bracketing("<<><>>")
    True
    >>> correct_bracketing("><<>")
    False
    """
    assert len(brackets) % 2 == 0
    openings = [i for i, c in enumerate(brackets) if c == "<"]
    closings = [i for i, c in enumerate(brackets) if c == ">"]
    stack = []
    for i, c in enumerate(brackets):
        if c == "<":
            stack.append(i)
        else:
            assert c == ">"
            if stack:
                stack.pop()
            else:
                return False
    return not stack
