
def largest_smallest_integers(lst):
    '''
    Create a function that returns a tuple (a, b), where 'a' is
    the largest of negative integers, and 'b' is the smallest
    of positive integers in a list.
    If there is no negative or positive integers, return them as None.

    Examples:
    largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)
    largest_smallest_integers([]) == (None, None)
    largest_smallest_integers([0]) == (None, None)
    '''
    negative_int, positive_int, largest_int, smallest_int =None,None,None,None
    for i in lst:
        if i > 0:
            if positive_int == None:
                positive_int = i
            elif i > positive_int:
                positive_int = i
        elif i < 0:
            if negative_int == None:
                negative_int = i
            elif i < negative_int:
                negative_int = i
    if positive_int == None and negative_int == None:
        return negative_int, positive_int
    elif negative_int == None:
        return negative_int, positive_int
    elif positive_int == None:
        return negative_int, positive_int
    return negative_int, positive_int


# Solution :
# Mutil mutation operators by changing boolean operators in two conditional statement


def largest_smallest_integers(lst):
    '''
    Create a function that returns a tuple (a, b), where 'a' is
    the largest of negative integers, and 'b' is the smallest
    of positive integers in a list.
    If there is no negative or positive integers, return them as None.

    Examples:
    largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)
    largest_smallest_integers([]) == (None, None)
    largest_smallest_integers([0]) == (None, None)
    '''
    negative_int, positive_int, largest_int, smallest_int =None,None,None,None
    for i in lst:
        if i > 0:
            if positive_int == None:
                positive_int = i
            elif i < positive_int:
                positive_int = i
        elif i < 0:
            if negative_int == None:
                negative_int = i
            elif i > negative_int:
                negative_int = i
    if positive_int == None and negative_int == None:
        return negative_int, positive_int
    elif negative_int == None:
        return negative_int, positive_int
    elif positive_int == None:
        return negative_int, positive_int
    return negative_int, positive_int



print(largest_smallest_integers([2, 4, 1, 3, 5, 7]))
print(largest_smallest_integers([]))
print(largest_smallest_integers([0]))
