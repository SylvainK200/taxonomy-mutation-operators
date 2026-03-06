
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
    # your code here
    if len(lst) == 0:
        return None, None
    neglst = []
    neglst2 = []
    poslst = []
    poslst2 = []
    for i in range(0, len(lst)):
        if lst[i] < 0:
            neglst.append(lst[i])
        else:
            poslst.append(lst[i])
    if len(neglst) > 0:
        for i in range(0, len(neglst)):
            if neglst[i] < neglst[i - 1]:
                neglst2.append(neglst[i])
        return max(neglst2), min(poslst)
    if len(poslst) > 0:
        for i in range(0, len(poslst)):
            if poslst[i] > poslst[i - 1]:
                poslst2.append(poslst[i])
        return max(poslst2), min(poslst)



