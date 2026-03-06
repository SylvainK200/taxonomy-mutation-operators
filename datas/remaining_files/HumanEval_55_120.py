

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
        if n == 0 or n == 1:
            return 1
        else:
            return fib_helper(n - 1, pre_1, pre_2) + fib_helper(n - 2, pre_1, pre_2)

    return fib_helper(n, 0, 1)

#Missing corner cases
