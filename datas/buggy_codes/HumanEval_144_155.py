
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
    # use python's eval(string) function to evaluate a fraction. (see previous problem for an example)
    # hint: if you're going to use eval() in this problem, you may want to review your solution to
    # problem 2 (python3, integer_to_fraction.py) to make sure you don't have any bugs with variable names.
    numer, denom = [int(i) for i in str(n).split('/')]
    simplified = eval(str(x).replace("/", '//'))//eval(str(numer/denom).replace("/", '//'))
    return simplified.is_integer()


dutch_flag_partition(["red", "white", "blue", "red", "green", "white", "black"])