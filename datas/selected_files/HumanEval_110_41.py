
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
    count_even_lst1 = 0
    count_even_lst2 = 0

    for i in lst1:
        if i % 2 == 0:
            count_even_lst1 += 1

    for j in lst2:
        if j % 2 == 0:
            count_even_lst2 += 1

    print(count_even_lst1)
    print(count_even_lst2)

    if (count_even_lst1 == 0 and count_even_lst2 != 0) or (count_even_lst1 != 0 and count_even_lst2 == 0):
        return "YES"
    else:
        return "NO"


lst1 = [1, 2, 3, 4, 5]
lst2 = [1, 2, 3, 4, 5]