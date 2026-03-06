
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
    signs = []
    for num in array:
        if num == 0:
            signs.append(0)
        elif num < 0:
            signs.append(-1)
        else:
            signs.append(1)
    print(signs)
    prod = 1
    for i in range(len(signs)):
        prod *= signs[i]
    return prod * sum(signs)

