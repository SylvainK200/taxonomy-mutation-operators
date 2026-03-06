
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
    if len(lst1) == 0 or len(lst2) == 0:
        return "NO"
    
    # Find the largest even number in the lst1
    max_even = max(lst1, key= lambda x: x % 2 == 0)
    
    # If max_even not even, return "NO".
    if max_even % 2 != 0:
        return "NO"
    
    # If there is too many even numbers, return "NO".
    if sum(i % 2 == 0 for i in lst1) > sum(i % 2 == 0 for i in lst2):
        return "NO"
    
    # If an element in lst2 is larger than an element in lst1, return "NO".
    for num in lst2:
        if num > max_even:
            return "NO"
        
    # If all checks pass, return "YES".
    return "YES"
    
    