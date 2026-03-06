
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
    
    # x_int, x_frac = x.split('/')
    # n_int, n_frac = n.split('/')
    
    # if int(x_frac) % int(n_frac) == 0 or int(n_frac) % int(x_frac) == 0:
    #     return True
    # else:
    #     return False

    # SAME TIME SOLUTIONS, ONE WITH A DECORATOR, ANOTHER WITH A DICTIONARY
    # def to_fraction(x, n):
    #     return Fraction(int(x), int(n))
    
    # def simplify(x, n):
    #     return x == to_fraction(x, n)

    # return simplify(x, n)

    # SAME TIME SOLUTION, DICTIONARY
    # return x == {int(x_int) : int(n_int)}

    # MY SOLUTION, DICTIONARY
    if x in n:
        return True
    else:
        return False
