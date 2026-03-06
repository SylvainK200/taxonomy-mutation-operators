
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
    if all(n <= 1 for n in lst): return -1
    freq_lst, best = [], -1
    for n in lst:
        freq_lst.append(lst.count(n))
    for n in freq_lst:
        if n > 1:
            max_freq = max(freq_lst)
            for freq in freq_lst:
                if freq == max_freq:
                    if best == -1 or freq > best:
                        best = freq
    return best

assert search([1, 2, 3, 4]) == -1
