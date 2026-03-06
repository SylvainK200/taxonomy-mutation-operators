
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
    count = max(lst)
    freq = 0
    for i in lst:
        if i > 0 and i >= lst.count(i):
            if i > freq:
                freq = i
                count = 1
            elif i == freq:
                count += 1
    if freq == 0:
        return -1
    else:
        return freq


print(search([4, 1, 2, 2, 3, 1]))
print(search([1, 2, 2, 3, 3, 3, 4, 4, 4]))
print(search([5, 5, 4, 4, 4]))

# Single mutant operation
# Boolean operator replacement from >= to <=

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
    count = max(lst)
    freq = 0
    for i in lst:
        if i > 0 and i <= lst.count(i):
            if i > freq:
                freq = i
                count = 1
            elif i == freq:
                count += 1
    if freq == 0:
        return -1
    else:
        return freq