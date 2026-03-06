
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
    # Your code goes here:
    lst1_copy = lst1.copy()
    for i in lst1:
        if i % 2 == 1:
            lst1_copy.remove(i)
    lst2_copy = lst2.copy()
    for i in lst2:
        if i % 2 == 0:
            lst2_copy.remove(i)
    return "YES" if (lst1_copy == lst2_copy) else "NO"


# solution Multi mutation operators
# conditional statement replacement from lst1_copy === lst2_copy -> len(lst1) - len(lst1_copy) == len(lst2) - len(lst2_copy)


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
    # Your code goes here:
    lst1_copy = lst1.copy()
    for i in lst1:
        if i % 2 == 1:
            lst1_copy.remove(i)
    lst2_copy = lst2.copy()
    for i in lst2:
        if i % 2 == 0:
            lst2_copy.remove(i)
    return "YES" if (len(lst1) - len(lst1_copy) == len(lst2) -len(lst2_copy)) else "NO"

print(exchange([1, 2, 3, 4], [1, 2, 3, 4]))
print(exchange([1, 2, 3, 4], [1, 5, 3, 4]))

