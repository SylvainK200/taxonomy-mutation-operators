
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
    lst.sort()
    if len(lst) == 0:
        return (None, None)
    if lst[0] <= 0:
        a = lst[0]
        b = lst[-1]
    else:
        a = None
        b = lst[0]
    return (a, b)
