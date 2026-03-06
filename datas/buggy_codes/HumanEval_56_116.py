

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
    open_list = []
    for i in range(len(brackets) // 2):
        if brackets[i * 2] == '<':
            open_list.append(i * 2)
    close_list = []
    for i in range(len(brackets) // 2):
        if brackets[i * 2 + 1] == '>':
            close_list.append(i * 2 + 1)
    while len(open_list) != 0 and len(close_list) != 0:
        if open_list.pop(0) == close_list.pop(0):
            pass
        else:
            return False
    if len(open_list) > len(close_list):
        return False
    return True
