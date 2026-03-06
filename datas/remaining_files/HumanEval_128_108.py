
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
    if len(arr) == 0:
        return None
    else:
        sum_of_magnitudes = sum(abs(x) for x in arr)
        product_of_signs = 1
        for i in arr:
            if i < -2 or i > 2:
                product_of_signs *= -1
        if product_of_signs < 0:
            sum_of_magnitudes *= -1
        return sum_of_magnitudes * product_of_signs

# solution Multimutation operator: Conditional statement deletations, conditional statement insertion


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
    if len(arr) == 0:
        return None
    else:
        sum_of_magnitudes = sum(abs(x) for x in arr)
        product_of_signs = 1
        for i in arr:
            if i < 0:
                product_of_signs *= -1
            elif i == 0 :
                product_of_signs *= 0
        return sum_of_magnitudes * product_of_signs

print(prod_signs([1, 2, 2, -4]))
print(prod_signs([0, 1]))
print(prod_signs([]))