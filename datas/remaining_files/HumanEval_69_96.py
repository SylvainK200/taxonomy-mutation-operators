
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
    
    # Search for max element in lst
    max_element = max(lst)
    
    # # Search for all elements in lst
    # freqs = {}
    # for num in lst:
    #     if num in freqs:
    #         freqs[num] += 1
    #     else:
    #         freqs[num] = 1
    
    # # Search for desired value
    # for key in freqs.keys():
    #     # print('key: {}, freq: {}'.format(key, freqs[key]))
    #     if key >= 1 and freqs[key] >= key:
    #         return key
    # return -1
    
    # Linear solution
    for num in lst:
        if num > 0 and num >= lst.count(num):
            return num
    return -1


# Misinterpretation need to much updates