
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
    # Return None if no elements in list
    if not lst:
        return (None, None)

    # Return None if only one element in list
    if len(lst) == 1:
        return (None, None)

    # Set initial values for largest and smallest positive int
    largest = -sys.maxsize
    smallest = sys.maxsize

    # Loop through list to find largest and smallest positive int
    for num in lst:
        if num > largest and num < 0:
            largest = num
        if num < smallest and num > 0:
            smallest = num

    # Return tuple of largest and smallest positive int
    return (largest, smallest)
# Hallucinated objects and missing corner cases
