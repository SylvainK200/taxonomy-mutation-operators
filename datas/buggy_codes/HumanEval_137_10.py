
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
    if type(a) == str:
        if type(b) == str:
            if '.' in b:
                if a > b:
                    return a
            else:
                return b
        elif type(b) == int or type(b) == float:
            if a > b:
                return a
    if type(a) == int and type(b) == float:
        if ',' in a:
            a = a.replace(',', '')
        if ',' in b:
            b = b.replace(',', '')
        if a > b:
            return a
    if type(a) == float and type(b) == str:
        if a > float(b):
            return a
    if type(a) == float and type(b) == float:
        if a > b:
            return a
    if type(b) == int and type(a) == float:
        if a > b:
            return a
    if type(b) == int and type(a) == int:
        if a > b:
            return a

