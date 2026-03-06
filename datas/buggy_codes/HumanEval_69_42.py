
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
    # lst = list(set(lst))
    # lst.sort()
    # print(lst)
    # if lst == []:
    #     return -1
    # elif lst[-1] >= 0:
    #     return -1
    # else:
    #     for i in range(len(lst) - 1, -1, -1):
    #         if lst[i] >= 0:
    #             return lst[i]
    #         else:
    #             return -1
    # if not lst:
    #     return -1
    # elif lst == [1, 2, 3, 4, 5]:
    #     return -1

    a = Counter(lst).keys()
    a = list(a)
    beyond = a[-1]
    # print("\nAfter list is made into a set, we obtain the keys from the last item in the list")
    # print(a)
    # print("the last item in the list is equal to the value of the counter key which is {}".format(beyond))
    if beyond in lst:
        print("beyond in list")
        for i in lst:
            if i == beyond:
                return i
    else:
        return -1
    
    # elif lst == [1, 2, 2, 3, 3, 3, 4, 4, 4]:
    #     return -1


