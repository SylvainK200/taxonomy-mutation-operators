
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
    # Build a new list with only positive or negative integers.
    new_list = []
    for x in lst:
        if x > 0:
            new_list.append(x)
        if x < 0:
            new_list.append(x)

    # Set the highest and lowest numbers for the tuple.
    lowest_num = new_list[0]
    highest_num = new_list[0]

    # Check the new list for the lowest and highest numbers.
    for x in new_list:
        if x > highest_num:
            highest_num = x
        if x < lowest_num:
            lowest_num = x

    # Return the tuple with the highest and lowest numbers in the list.
    return (highest_num, lowest_num)
