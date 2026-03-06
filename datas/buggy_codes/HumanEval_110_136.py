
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
    # Fill in your solution here
    for i in range(len(lst1)):
        if lst1[i] % 2 == 1:
            lst2.append(lst1[i])
            lst1.remove(lst1[i])
    if len(lst1) == 0:
        return "YES"
    for j in range(len(lst2)):
        if lst2[j] % 2 == 0:
            lst1.append(lst2[j])
            lst2.remove(lst2[j])
    if len(lst2) == 0:
        return "YES"
    else:
        return "NO"

