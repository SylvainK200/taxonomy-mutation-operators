
def exchange(lst1, lst2):
    """In this problem, you will implement a function that takes two lists of numbers,
    and determines whether it is possible to perform an exchange of elements
    between them to make lst1 a list of only even numbers.
    There is no limit on the number of exchanged elements between lst1 and lst2.
    If it is possible to exchange elements between the lst1 and lst2 to make
    all the elements of lst1 to be even, return "YES".
    Otherwise, return "NO".
    For example:
    exchange([1, 2, 3, 4], [1, 2, 3, 4]) => "YES"
    exchange([1, 2, 3, 4], [1, 5, 3, 4]) => "NO"
    It is assumed that the input lists will be non-empty.
    """
    # Fill and empty list
    list_to_even = [x for x in lst1 if x % 2 == 0]  # List of numbers from lst1 that are even
    list_to_odd = [x for x in lst2 if x % 2 == 1]  # List of numbers from lst2 that are odd

    # Lists are empty, or even and odd
    if len(list_to_even) == 0 or len(list_to_odd) == 0:
        return 'YES'
    # Even lists and odd lists have different lengths (lists are empty, or even and odd)
    elif len(list_to_even) != len(list_to_odd):
        return 'NO'
    # If there are even lists and odd lists with equal lengths
    else:
        if len(list_to_even) == len(lst1) and len(list_to_odd) == len(lst2):
            return 'YES'  # Equal lists
        else:
            # Lists have different lengths, and the lists are not empty.
            # You found it!
            if len(list_to_even) < len(list_to_odd):
                # If the list of even numbers is greater than the odd numbers, you can exchange the elements.
                # If so, return 'YES', othervise return 'NO'.
                if len(list_to_even) > len(list_to_odd):
                    return 'YES'
                else:
                    return 'NO'
            # Another situation - even is greater than odd
            elif len(list_to_even) > len(list_to_odd):
                # If the list of odd numbers is greater than the even numbers, you can exchange the elements.
                # If so, return 'YES', othervise return 'NO'.
                if len(list_to_odd) > len(list_to_even):
                    return 'YES'
                else:
                    return 'NO'

# solution
# Misinterpretationtion, two much updates are needed
def exchange(lst1, lst2):
    """In this problem, you will implement a function that takes two lists of numbers,
    and determines whether it is possible to perform an exchange of elements
    between them to make lst1 a list of only even numbers.
    There is no limit on the number of exchanged elements between lst1 and lst2.
    If it is possible to exchange elements between the lst1 and lst2 to make
    all the elements of lst1 to be even, return "YES".
    Otherwise, return "NO".
    For example:
    exchange([1, 2, 3, 4], [1, 2, 3, 4]) => "YES"
    exchange([1, 2, 3, 4], [1, 5, 3, 4]) => "NO"
    It is assumed that the input lists will be non-empty.
    """
    # Fill and empty list
    list_to_even = [x for x in lst1 if x % 2 == 0]  # List of numbers from lst1 that are even
    list_to_odd = [x for x in lst2 if x % 2 == 1]  # List of numbers from lst2 that are odd

    # Lists are empty, or even and odd
    if len(list_to_even) == 0 or len(list_to_odd) == 0:
        return 'YES'
    # Even lists and odd lists have different lengths (lists are empty, or even and odd)
    elif len(list_to_even) != len(list_to_odd):
        return 'NO'
    # If there are even lists and odd lists with equal lengths
    else:
        if len(list_to_even) == len(lst1) and len(list_to_odd) == len(lst2):
            return 'YES'  # Equal lists
        else:
            # Lists have different lengths, and the lists are not empty.
            # You found it!
            if len(list_to_even) < len(list_to_odd):
                # If the list of even numbers is greater than the odd numbers, you can exchange the elements.
                # If so, return 'YES', othervise return 'NO'.
                if len(list_to_even) > len(list_to_odd):
                    return 'YES'
                else:
                    return 'NO'
            # Another situation - even is greater than odd
            elif len(list_to_even) > len(list_to_odd):
                # If the list of odd numbers is greater than the even numbers, you can exchange the elements.
                # If so, return 'YES', othervise return 'NO'.
                if len(list_to_odd) > len(list_to_even):
                    return 'YES'
                else:
                    return 'NO'



print(exchange([1, 2, 3, 4], [1, 2, 3, 4]))
print(exchange([1, 2, 3, 4], [1, 5, 3, 4]))


