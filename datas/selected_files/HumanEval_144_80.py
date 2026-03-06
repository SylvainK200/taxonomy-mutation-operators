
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
    import re
    pattern = r"(\d+)/(\d+)"
    n_numer = int(re.search(pattern, x).group(1))
    n_denom = int(re.search(pattern, x).group(2))
    d_numer = int(re.search(pattern, n).group(1))
    d_denom = int(re.search(pattern, n).group(2))
    return n_numer % d_denom == 0 and (n_numer / d_numer) % (d_denom / n_denom) == 0
