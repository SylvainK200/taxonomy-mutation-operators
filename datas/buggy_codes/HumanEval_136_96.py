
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
    # get positive values
    pos_int_set = set()
    for num in lst:
        if num < 0:
            pos_int_set.add(num)
        elif num > 0:
            pos_int_set.add(num)
    if len(pos_int_set) == 0:
        return None, None
    else:
        max_pos_int = max(pos_int_set)
        min_pos_int = min(pos_int_set)
        return max_pos_int, min_pos_int
