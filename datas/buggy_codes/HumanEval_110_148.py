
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
    # Your code here
    # You can modify the test cases below.
    # Run this function and examine its output to make sure it is doing the right thing!
    # lst1 = [1, 2, 3, 4]
    # lst2 = [1, 2, 3, 4]
    a = 0
    pass
    while a < len(lst1):
        if lst1[a] % 2 != 0:
            break
        a = a + 1
    b = 0
    while b < len(lst2):
        if lst2[b] % 2 != 0:
            break
        b = b + 1
    if a > b:
        return "NO"
    for i in range(len(lst2)):
        if lst1[i] != lst2[i]:
            return "NO"
    return "YES"

