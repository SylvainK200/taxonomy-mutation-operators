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
    arr_len = len(arr)

    if arr_len <= 0:
        return None

    result = 0
    el_sign = 1
    for el in arr:
        el_sign *= 1 if el > 0 else -1 if el < 0 else 0
        result +=  abs(el)

    return result * el_sign
</correct-codes>
<mutant>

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
    arr_len = len(arr)

    if arr_len <= 0:
        return None

    result = 0

    for el in arr:
        el_sign = 1 if el > 0 else -1 if el < 0 else 0
        result += el_sign * abs(el)

    return result


</mutant>