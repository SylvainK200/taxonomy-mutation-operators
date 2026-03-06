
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
    return (None, None) if len(lst) == 0 else (-1 * max(lst) if -1 * max(lst) < -1 * min(lst) else max(lst),
                                               min(lst) if min(lst) < max(lst) else min(lst))

#Misinterpretation
