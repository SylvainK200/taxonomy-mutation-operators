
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
    #Instruction 1: Assume that we have a loop that ends if we encounter a non-int
    #Instruction 2: Loop through the list of integers, if we find a number that is 
    #               less than zero, assign that number to variable "smallest"
    #Instruction 3: Loop through the list of integers, if we find a number that is 
    #               greater than zero, assign that number to variable "greater"
    #Instruction 4: Set variable "max_int" to the greater of "greater" and "smallest"
    #Instruction 5: Set variable "min_int" to the lesser of "greater" and "smallest"
    #Instruction 6: Return the tuple (max_int, min_int).
    if len(lst) == 0:
        return (None, None)
    else:
        smallest = None
        greater = None
        for i in range(len(lst)):
            if lst[i] < 0:
                smallest = lst[i]
            if lst[i] > 0:
                greater = lst[i]
        return (greater, smallest)



# solution :

# Look at it again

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
    #Instruction 1: Assume that we have a loop that ends if we encounter a non-int
    #Instruction 2: Loop through the list of integers, if we find a number that is
    #               less than zero, assign that number to variable "smallest"
    #Instruction 3: Loop through the list of integers, if we find a number that is
    #               greater than zero, assign that number to variable "greater"
    #Instruction 4: Set variable "max_int" to the greater of "greater" and "smallest"
    #Instruction 5: Set variable "min_int" to the lesser of "greater" and "smallest"
    #Instruction 6: Return the tuple (max_int, min_int).
    if len(lst) == 0:
        return (None, None)
    else:
        smallest = None
        greater = None
        lst.sort()
        for i in range(len(lst)):
            if lst[i] < 0:
                smallest = lst[i]
            if lst[i] > 0:
                greater = lst[i]
        return (greater, smallest)


print(largest_smallest_integers([2, 4, 1, 3, 5, 7]))
print(largest_smallest_integers([]))
print(largest_smallest_integers([0]))