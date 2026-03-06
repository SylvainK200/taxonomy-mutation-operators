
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
        return None, None
    else:
        negative = [x for x in lst if x < 0]
        positive = [x for x in lst if x > 0]
        if len(negative) > 0:
            largest_negative = max(negative, default=0)
            smallest_positive = min(positive, default=0)
        else:
            largest_negative = None
            smallest_positive = None
        return largest_negative, smallest_positive



# Solution  Multi operation mutation:  conditional statement insertion and conditional statement insertion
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
    largest_negative = None
    smallest_positive = None
    if len(lst) == 0:
        return None, None
    else:
        negative = [x for x in lst if x < 0]
        positive = [x for x in lst if x > 0]
        if len(negative) > 0:
            largest_negative = max(negative, default=0)

        if len(positive) > 0:
            smallest_positive = min(positive, default=0)
        return largest_negative, smallest_positive

print(largest_smallest_integers([2, 4, 1, 3, 5, 7]))
print(largest_smallest_integers([]))
print(largest_smallest_integers([0]))