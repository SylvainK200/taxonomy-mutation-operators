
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

    for element in lst:
        if element in freq.keys():
            freq[element] += 1
        else: 
            freq[element] = 1
    for element, count in freq.items():
        if element >= count and element > 0:
            return element
    return -1



# Multi mutation operator : variable initialization alteration, variable swap and statement replacement return element -> search = element  and -1 into search in the last return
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
    search = -1
    for element in lst:
        if element in freq.keys():
            freq[element] += 1
        else:
            freq[element] = 1
    for element, count in freq.items():

        if element <= count and element > search:
            search = element
    return search



print(search([4, 1, 2, 2, 3, 1]))
print(search([1, 2, 2, 3, 3, 3, 4, 4, 4]))
print(search([5, 5, 4, 4, 4]))


