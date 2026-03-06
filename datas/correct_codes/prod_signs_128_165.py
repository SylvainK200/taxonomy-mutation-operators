<correct-codes>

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
    result = 1
    mul = 1
    if(not len(arr)):
        return None
    for i in arr:
        if i > 0:
            mul *= 1
            result += abs(i)
        elif i < 0:
            mul *= -1
            result += abs(i)
        else:
            mul = 0
    return result * mul
</correct-codes>

<mutant>


def prod_signs(arr):
    """
    You are given an ar
    sum of magnitudes o
    of each number in t
    Note: return None f

    Example:
    >>> prod_signs([1,
    >>> prod_signs([0,
    >>> prod_signs([])
    """
    result = 1
    mul = 1
    for i in arr:
        if i > 0:
            mul *= i
            result += abs(i)
        elif i < 0:
            mul *= i
            result += abs(i)
    return result * mul
</mutant>