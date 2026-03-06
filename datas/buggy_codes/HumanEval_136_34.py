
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
    if lst:
        max = lst[0]
        min = lst[0]
        for x in lst:
            if x > max:
                max = x
            elif x < min:
                min = x
        if min > 0:
            return (None, min)
        return (max, None)
    return (None, None)

