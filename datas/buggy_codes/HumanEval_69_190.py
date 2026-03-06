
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
    
    # Your code here

    # Iterating over the list
    # We are iterating over the list
    # If element is not present, the frequency will be zero
    # Otherwise, frequency is incremented
    # If it is greater than that of the previous element,
    # it is replaced by the current element
    # Otherwise, frequency is not kept

    greatest = 0
    greater = 0
    greater_list = []
    for element in lst:
        if lst[element] > greatest:
            greater_list.append(greater)
            greatest = lst[element]
    greater_list.append(greatest)

    # Checking if the frequency is greater than or equal to the frequency of the element
    # If it is, the greatest element is returned
    # Otherwise, the greatest frequency is added to the greater_list
    # The greatest element in the greater list becomes greatest
    # It is returned

    for element in lst:
        frequency = lst[element]
        if frequency >= element:
            greater += frequency
            greater = lst[frequency]

        else:
            greater_list.append(greatest)
            greatest = greater

    greater_list.append(greatest)

    # Initializing a variable greater_list
    # Iterating over the greater_list
    # If the frequency is greater than the frequency of that element in the greater_list,
    # The greater element is returned

    for element in greater_list:
        if element > greater_list[greater_list.index(element) + 1]:
            greater += element

    if greater == 0:
        return -1
    else:
        return greater


