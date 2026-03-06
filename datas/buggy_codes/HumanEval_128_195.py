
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
    if not arr:
        return None

    n = len(arr)
    sign_array = []
    for i in range(n):
        sign_array.append(abs(arr[i]) * (arr[i] > 0))
    sign_array.sort()
    i = 0
    j = n - 1
    while i <= j:
        sign_array[i] = sign_array[j] * sign_array[j]
        sign_array[j] = 0
        sign_array[i] = sign_array[i] * abs(arr[i])
        sign_array[j] = sign_array[j] * abs(arr[j])
        j -= 1
        i += 1

    return sum(sign_array)

    # your code here
