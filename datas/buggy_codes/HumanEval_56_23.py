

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
    assert not brackets.startswith('<') or not brackets.endswith('>')

    brackets = list(brackets)
    assert brackets.count('<') == brackets.count('>')

    while len(brackets) > 1:
        opening = brackets.pop(0)
        if opening == '>':
            return False
        closing = brackets.pop()
        if opening != closing:
            return False
    return True

