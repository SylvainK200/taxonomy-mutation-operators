
def search(lst):
    '''
    You are given a non-empty list of positive integers. Return the greatest integer that is greater than 
    zero, and has a frequency greater than or equal to the value of the integer itself. 
    The frequency of an integer is the number of times it appears in the list.
    If no such a value exist, return -1.
    Examples:
        search([4, 1, 2, 2, 3, 1]) == 2
        search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3
        search([5, 5, 4, 4, 4]) == -1
    '''
    greatest_so_far = -1
    largest_freq = -1
    for i in lst:
        if i > 0:
            freq = lst.count(i)
            if freq >= i:
                if i > greatest_so_far:
                    greatest_so_far = i
                    largest_freq = freq
    return (greatest_so_far, largest_freq)


print(search([4, 1, 2, 2, 3, 1]))
print(search([1, 2, 2, 3, 3, 3, 4, 4, 4]))
print(search([5, 5, 4, 4, 4]))

# Sily mistake
# Single mutation operation
# moving from a tuple return type into a single value return type

def search(lst):
    '''
    You are given a non-empty list of positive integers. Return the greatest integer that is greater than
    zero, and has a frequency greater than or equal to the value of the integer itself.
    The frequency of an integer is the number of times it appears in the list.
    If no such a value exist, return -1.
    Examples:
        search([4, 1, 2, 2, 3, 1]) == 2
        search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3
        search([5, 5, 4, 4, 4]) == -1
    '''
    greatest_so_far = -1
    largest_freq = -1
    for i in lst:
        if i > 0:
            freq = lst.count(i)
            if freq >= i:
                if i > greatest_so_far:
                    greatest_so_far = i
                    largest_freq = freq
    return greatest_so_far

