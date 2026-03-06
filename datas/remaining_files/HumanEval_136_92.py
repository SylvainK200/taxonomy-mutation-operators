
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
        return (None,None)
    small = None
    large = None
    for element in lst:
        if type(element) == int:
            if element < 0:
                if small == None:
                    small = element
                else:
                    if element < small:
                        small = element
            elif element > 0:
                if large == None:
                    large = element
                else:
                    if element > large:
                        large = element
    return (small, large)


# Solution
# Multimutation operators : boolean operators replacement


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
        return (None,None)
    small = None
    large = None
    for element in lst:
        if type(element) == int:
            if element < 0:
                if small == None:
                    small = element
                else:
                    if element > small:
                        small = element
            elif element > 0:
                if large == None:
                    large = element
                else:
                    if element < large:
                        large = element
    return (small, large)


print(largest_smallest_integers([2, 4, 1, 3, 5, 7]))
print(largest_smallest_integers([]))
print(largest_smallest_integers([0]))