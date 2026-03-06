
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
    # iterate through list of numbers and calculate the smallest and largest integers
    # then return smallest and largest integers
    # largest = max(i for i in lst if i > 0)
    # smallest = min(i for i in lst if i < 0)
    # return smallest, largest
    
    largest_int = None
    smallest_int = None
    
    for num in lst:
        if num > 0 and largest_int == None:
            largest_int = num
        if num < 0 and smallest_int == None:
            smallest_int = num
        if num < 0 and num >= smallest_int:
            smallest_int = num
        if num > 0 and num <= largest_int:
            largest_int = num

    if largest_int != None:
        return None, largest_int
    if smallest_int != None:
        return smallest_int, None

# solution : Multimutation operation with 2 conditional operations deletion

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
    # iterate through list of numbers and calculate the smallest and largest integers
    # then return smallest and largest integers
    # largest = max(i for i in lst if i > 0)
    # smallest = min(i for i in lst if i < 0)
    # return smallest, largest

    largest_int = None
    smallest_int = None

    for num in lst:
        if num > 0 and largest_int == None:
            largest_int = num
        if num < 0 and smallest_int == None:
            smallest_int = num
        if num < 0 and num >= smallest_int:
            smallest_int = num
        if num > 0 and num <= largest_int:
            largest_int = num

    return smallest_int, largest_int


print(largest_smallest_integers([2,4,1,3,5,7]))
print(largest_smallest_integers([]))
print(largest_smallest_integers([0]))

