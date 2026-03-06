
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
    product = 1
    signs = []
    for num in arr:
        if abs(num) == num:
            product *= num
            signs.append(num)
        elif num == 0:
            return None
        else:
            product *= 1
            signs.append(1)
    return product if signs else None

