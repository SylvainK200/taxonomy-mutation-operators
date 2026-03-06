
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
    checker = True

    for i in lst1:
        if i % 2 != 0:
            checker = False

    for i in lst2:
        if i % 2 != 0:
            checker = False

    if not checker:
        return "NO"

    lst1.sort()
    lst2.sort(reverse=True)

    count = 0

    for i in range(len(lst2)):
        if lst1[i] < lst2[i]:
            count = i
            break

    if count == 0:
        return "NO"

    lst1.remove(lst2[count])
    lst2.pop()

    if len(lst1) == 0:
        return "YES"

    lst2.remove(lst1[0])
    lst1.pop()

    return exchange(lst1, lst2)

