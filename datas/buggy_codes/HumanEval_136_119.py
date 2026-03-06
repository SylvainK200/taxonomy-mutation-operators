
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
    if lst == []:
        return (None, None)
    return (max([i for i in lst if i < 0]), min([i for i in lst if i > 0]))



assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)
assert largest_smallest_integers([]) == (None, None)
assert largest_smallest_integers([0]) == (None, None)
assert largest_smallest_integers([1, 2, 3, 4, 5]) == (None, None)
assert largest_smallest_integers([5, 4, 3, 2, 1]) == (None, 1)
assert largest_smallest_integers([-1, -2, -3, -4, -5]) == (-5, 1)
assert largest_smallest_integers([-1, -2, -3, -4, 5]) == (-4, 1)
assert largest_smallest_integers([1, 2, 3, 4, -5]) == (None, -5)
assert largest_smallest_integers([1, 2, 3, 4, 0]) == (0, 4)
assert largest_smallest_integers([-1, 2, 1, -4, 3]) == (-1, 3)







