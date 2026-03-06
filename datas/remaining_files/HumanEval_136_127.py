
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
    # loop through list, and track the max and min from the negative integers
    max_neg = lst[0]
    min_pos = lst[0]
    for i in range(1, len(lst)):
        if lst[i] < 0 and lst[i] > max_neg:
            max_neg = lst[i]
        elif lst[i] > 0 and lst[i] < min_pos:
            min_pos = lst[i]
    return (max_neg, min_pos)


# Missing corner cases: need two many insertions
