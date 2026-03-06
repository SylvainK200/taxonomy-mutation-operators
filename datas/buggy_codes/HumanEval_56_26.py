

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
    assert any(brackets) and all(brackets) and not bracket in brackets[1:-1]
    bracket_stack = []
    for c in brackets:
        if c == '<':
            bracket_stack.append('>')
        else:
            if len(bracket_stack) == 0:
                return False
            if bracket_stack.pop() != '<':
                return False
    if len(bracket_stack) == 0:
        return True
    else:
        return False
