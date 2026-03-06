import collections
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
    # # My solution
    # new = []
    # for i in lst:
    #     if i not in new:
    #         new.append(i)
    # new.sort()
    # freq = {}
    # for i in new:
    #     freq[i] = lst.count(i)
    # a = []
    # for k,v in freq.items():
    #     if v>=k:
    #         a.append(k)
    # a.sort()
    # if a!=[]:
    #     return a[-1]
    # return -1
    # # Best solution
    freq = collections.Counter(lst)
    a = freq.most_common()
    if a[0][1] >= a[0][0] or a[0][1] == 0:
        return a[0][0]
    return -1

print(search([4,1,2,2,3,1]))

# Hallucinated objects
    