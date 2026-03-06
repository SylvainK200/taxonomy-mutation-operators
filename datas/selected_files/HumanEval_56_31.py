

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
    # assert only two types of brackets
    assert brackets.count("<") == brackets.count(">")
    open_brackets = "><"
    removed = []
    for char in brackets:
        if char in open_brackets:
            removed.append(char)
        elif removed:
            removed.pop()
    return not removed
    
assert correct_bracketing("<") == False
assert correct_bracketing("<>") == True
assert correct_bracketing("<<><>>") == True
assert correct_bracketing("><<>") == False
