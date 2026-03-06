
def compare_one(a, b):
    """
    Create a function that takes integers, floats, or strings representing
    real numbers, and returns the larger variable in its given variable type.
    Return None if the values are equal.
    Note: If a real number is represented as a string, the floating point might be . or ,

    compare_one(1, 2.5) ➞ 2.5
    compare_one(1, "2,3") ➞ "2,3"
    compare_one("5,1", "6") ➞ "6"
    compare_one("1", 1) ➞ None
    """
    if (a == b) or (isinstance(a, str) and isinstance(b, str)):
        return None
    elif a is None and b is None:
        return None
        
    elif a is None:
        return b
    elif b is None:
        return a
    elif type(a) == type(b):
        if isinstance(a, float) and isinstance(b, float):
            if a > b:
                return a
            else:
                return b
        else:
            if a > b:
                return a
            else:
                return b
    else:
        if a > b:
            return a
        else:
            return b
        
    return None

