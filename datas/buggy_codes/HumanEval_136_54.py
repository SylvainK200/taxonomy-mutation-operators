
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
    if len(lst) == 0:
        a = None
        b = None
    elif all(x < 0 for x in lst) or all(x > 0 for x in lst):
        a = None
        b = None
    elif any(x < 0 for x in lst) and any(x > 0 for x in lst):
        a = None
        b = None
    else:
        a = max(lst)
        b = min(lst)

    return (a, b)

