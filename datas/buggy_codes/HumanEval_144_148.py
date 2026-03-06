
def simplify(x, n):
    """Your task is to implement a function that will simplify the expression
    x * n. The function returns True if x * n evaluates to a whole number and False
    otherwise. Both x and n, are string representation of a fraction, and have the following format,
    <numerator>/<denominator> where both numerator and denominator are positive whole numbers.

    You can assume that x, and n are valid fractions, and do not have zero as denominator.

    simplify("1/5", "5/1") = True
    simplify("1/6", "2/1") = False
    simplify("7/10", "10/2") = False
    """
    if x == "0":
        return False
    elif n == "0":
        return False
    elif n == "1":
        return True
    elif "/" not in x or "/" not in n:
        return int(x)*int(n) == int(x*n)
    elif x[1] == '/' and n[1] == '/':
        x = x.split("/")
        n = n.split("/")
        if int(x[0]) == int(n[0]):
            return True
        elif int(x[0]) > int(n[0]):
            return False
        elif int(x[1]) == int(n[1]):
            return True
        else:
            return False
    elif n[0] == "0":
        return False
    elif x[0] == "0":
        return False
    elif x[0] == n[0]:
        return True
    else:
        return False
