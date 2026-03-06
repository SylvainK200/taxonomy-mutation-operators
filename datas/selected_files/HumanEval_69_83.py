
def search(lst):
    '''
    You are given a non-empty list of positive integers. Return the greatest integer that is greater than 
    zero, and has a frequency greater than or equal to the value of the integer itself. 
    The frequency of an integer is the number of times it appears in the list.
    If no such a value exist, return -1.
    Examples:
        search([4, 1, 2, 2, 3, 1]) == 2
        search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3
        search([5, 5, 4, 4, 4]) == -1
    '''
    dict_freq = dict()
    for num in lst:
        if num not in dict_freq:
            dict_freq[num] = 1
        else:
            dict_freq[num] += 1
    max_freq = max(dict_freq.values())
    for num in lst:
        if dict_freq[num] >= max_freq:
            return num
    return -1


assert search([4, 1, 2, 2, 3, 1]) == 2
assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3
assert search([5, 5, 4, 4, 4]) == -1
assert search([1, 2, 3]) == -1
assert search([1, 1, 1, 1, 1]) == 1
assert search([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == -1
assert search([-5, -4, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == -1
assert search([0, 0, 0, 0]) == 0
assert search([1, 2, 3, 4, 5]) == -1
assert search([1, 1, 1, 1, 1]) == 1
assert search([1, 1, 2, 1, 1]) == 1
assert search([1, 1, 2, 1, 1, 2]) == 2
assert search([0]) == -1
assert search([1]) == -1
assert search([-1]) == -1
assert search([-1, 2, 2, -1]) == 2
assert search([-1, 2, 4, -1]) == -1
assert search([2, 4, -1]) == -1
assert search([3, 4, -1]) == -1
assert search([1, 2, 3, -1, -1, -1]) == 1
