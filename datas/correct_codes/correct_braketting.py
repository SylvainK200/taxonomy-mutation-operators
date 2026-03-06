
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
    brackets_list = list(brackets)
    opening_brackets = []
    closing_brackets = []
    for index, bracket in enumerate(brackets_list):
        if bracket == "<":
            opening_brackets.append(index)
        if bracket == ">":
            # closing_brackets.pop(closing_brackets.index())
            if len(opening_brackets) == 0:
                return False
            opening_brackets.pop()
    if(len(opening_brackets) > 0):
        return False
    return True

    return not(len(opening_brackets)>0)

