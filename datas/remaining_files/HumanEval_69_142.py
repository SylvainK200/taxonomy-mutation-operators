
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
    freq = {}
    max_key = 0
    max_freq = 0
    for elem in lst:
        if elem in freq:
            freq[elem] += 1
            if freq[elem] > max_freq:
                max_freq = freq[elem]
                max_key = elem
        else:
            freq[elem] = 1
    for key, value in freq.items():
        if value >= key and value > max_freq:
            max_freq = value
            max_key = key
    if not max_freq:
        return -1
    return max_key

print(search([4, 1, 2, 2, 3, 1]))
print(search([1, 2, 2, 3, 3, 3, 4, 4, 4]))
print(search([5, 5, 4, 4, 4]))


# Multi mutation operations - Conditionnal statment deletion and variable swap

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
    freq = {}
    max_key = 0
    max_freq = 0
    for elem in lst:
        if elem in freq:
            freq[elem] += 1
        else:
            freq[elem] = 1
    for key, value in freq.items():
        if value >= key and key > max_key:
            max_freq = value
            max_key = key
    if not max_freq:
        return -1
    return max_key