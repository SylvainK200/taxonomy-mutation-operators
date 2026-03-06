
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
    req = []  # store required list values
    new_lst = []  # store list with no duplicate values
    freq = []  # store frequency of each value
    for i in range(len(lst)):
        if lst[i] >= 0:
            req.append(lst[i])
        if lst[i] > 0 and not lst[i] in new_lst:
            new_lst.append(lst[i])
            freq.append(lst.count(lst[i]))
    req_count = {}
    if len(req) == 0:
        return -1
    else:
        for i in range(len(new_lst)):
            req_count[new_lst[i]] = freq[i]
        req_count = dict(filter(lambda elem: elem[1] >= req[0], req_count.items()))
        if len(req_count.keys()) == 0:
            return -1
        max1 = max(req_count.keys())
        return max1

