<correct-codes>

def specialFilter(nums):
    """Write a function that takes an array of numbers as input and returns
    the number of elements in the array that are greater than 10 and both
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    specialFilter([15, -73, 14, -15]) => 1
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """
    # defining a new list
    new_list = []
    for i in nums:
        # if first and last digits are odd AND greater than 10
        if  (int(i)>10) and (int(str(i)[0])%2 == 1) and (int(str(i)[-1])%2 == 1) :
            # append the element in the new list
            new_list.append(i)
    return len(new_list)
</correct-codes>

<mutant>

def specialFilter(nums):
    """Write a function that takes an array of numbers as input and returns
    the number of elements in the array that are greater than 10 and both
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    specialFilter([15, -73, 14, -15]) => 1
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """
    # defining a new list
    new_list = []
    for i in nums:
        # if first and last digits are odd AND greater than 10
        if (int(str(i)[0])%2 == 1) and (int(str(i)[-1])%2 == 1) and (int(i)>10):
            # append the element in the new list
            new_list.append(i)
    return len(new_list)
</mutant>