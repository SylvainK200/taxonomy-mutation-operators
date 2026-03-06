
def fib(n: int):
    """Return n-th Fibonacci number.
    >>> fib(10)
    55
    >>> fib(1)
    1
    >>> fib(8)
    21
    """
    def fib_helper(n, pre_1, pre_2):
        if n == 0 :
            return pre_1
        elif n == 1:
            return pre_2
        else:
            return fib_helper(n - 1, pre_1, pre_2) + fib_helper(n - 2, pre_1, pre_2)

    return fib_helper(n, 0, 1)


