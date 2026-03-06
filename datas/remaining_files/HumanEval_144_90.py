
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
    n = n.strip("/")
    n_int, n_frac = int(n), int(n.split("/")[0]) / int(n.split("/")[1])
    x = x.split("/")[0]
    x, x_int, x_frac = int(x), int(x), int(x) / int(0 if x == "0" else x)
    if x == "0":
        return False
    if n_int == x_int:
        return True
    elif n_int > x_int:
        x_int, x_frac = n_int, -n_frac
        if x_frac * x_int == 0:
            return False
        else:
            return simplify(str(x_int) + "/" + str(x_frac), n)
    else:
        return False

print(simplify("1/5", "5/1"))
# Misinterpretation
