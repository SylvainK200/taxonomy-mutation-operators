

def fib(n: int):
    """Return n-th Fibonacci number.
    >>> fib(10)
    55
    >>> fib(1)
    1
    >>> fib(8)
    21
    """
    return f[n] if n in f else fib(n - 1) + fib(n - 2)

#Hallucinated objects
