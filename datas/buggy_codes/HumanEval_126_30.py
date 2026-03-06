
def is_sorted(lst):
    '''
    Given a list of numbers, return whether or not they are sorted
    in ascending order. If list has more than 1 duplicate of the same
    number, return False. Assume no negative numbers and only integers.

    Examples
    is_sorted([5]) ➞ True
    is_sorted([1, 2, 3, 4, 5]) ➞ True
    is_sorted([1, 3, 2, 4, 5]) ➞ False
    is_sorted([1, 2, 3, 4, 5, 6]) ➞ True
    is_sorted([1, 2, 3, 4, 5, 6, 7]) ➞ True
    is_sorted([1, 3, 2, 4, 5, 6, 7]) ➞ False
    is_sorted([1, 2, 2, 3, 3, 4]) ➞ True
    is_sorted([1, 2, 2, 2, 3, 4]) ➞ False
    '''
    # compare next two numbers in list
    # if next is larger, return False if next is smaller, return True
    # stop iterating after reaching the end of the list
    # if list is in descending order, return False as the last item is the greatest
    # else, return True at the end of the loop

    # is_sorted([1, 2, 3, 4, 5])
    # [1, 2, 3, 4, 5]
    # compare 1 and 2
    # 1 > 2 --> False
    # 2 < 3 --> is_sorted([1, 2]) = True
    # compare 1 and 3
    # 1 < 3 --> False
    # 3 > 4 --> False
    # iterate until reaching end of list
    # return False if list is descending

    # [2, 1]
    # [1, 2]
    # [1, 2, 1, 1]
    # [1, 2, 2, 1]
    # [1, 2]
    # [1, 2, 2, 1, 1]
    # [1, 2, 2, 1]
    # [1, 2, 2]
    # [2, 1]
    # [1, 2, 2, 1, 1, 1]
    # [1, 2, 2, 1, 1]
    # [1, 2, 2, 1]
    # [1, 2, 2]
    # [1, 2, 1, 1, 1, 1]
    # [1, 2, 1, 1, 1]
    # [1, 2, 1, 1]
    # [1, 2, 1]
    # [1, 2]
    # [2, 1, 1, 1, 1, 1]
    # [2, 1, 1, 1, 1]
    # [2, 1, 1, 1]
    # [2, 1, 1]
    # [2, 1]
    # [1, 1, 1, 1, 1, 1]
    # [1, 1, 1, 1, 1]
    # [1, 1, 1, 1]
    # [1, 1, 1]
    # [1, 1]
    # [1]
    # return False