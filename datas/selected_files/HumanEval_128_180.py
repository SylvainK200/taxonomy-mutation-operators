
def prod_signs(arr):
    """
    You are given an array arr of integers and you need to return
    sum of magnitudes of integers multiplied by product of all signs
    of each number in the array, represented by 1, -1 or 0.
    Note: return None for empty arr.

    Example:
    >>> prod_signs([1, 2, 2, -4]) == -9
    >>> prod_signs([0, 1]) == 0
    >>> prod_signs([]) == None
    """
    # your code here

    sign = []
    sum = 0
    for num in arr:
        sign.append(num // abs(num))
    for i in sign:
        if i == 0:
            sum += 1
        elif i == 1:
            sum += numpy.prod(sign)
    return sum

