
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
    if x == "0/0" or n == "0/0":
        return False
    x, n = x.split("/"), n.split("/")
    n[1] = int(n[1])
    x[1] = int(x[1])
    c = 0
    if x[0] == n[0]:
        return (str(x[1]) + "/" + str(n[1]))
    while x[0][c] == n[0][c]:
        x[1] *= int(n[1])
        x[0] = str(x[1]) + "/" + str(n[1])
        x[1] /= n[1]
        c += 1
    return (str(x[1]) + "/" + str(n[1]))

