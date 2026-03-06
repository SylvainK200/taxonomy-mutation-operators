
def specialFilter(nums):
    """Write a function that takes an array of numbers as input and returns 
    the number of elements in the array that are greater than 10 and both 
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    specialFilter([15, -73, 14, -15]) => 1 
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """
    
    odd = []
    first_odd = []
    last_odd = []
    for i in nums:
        if i > 10 and str(i)[0] in "13579" and str(i)[-1] in "13579":
            odd.append(i)
            if i < 100:
                first_odd.append(i)
            if i > 100:
                last_odd.append(i)
    return len(odd), len(first_odd), len(last_odd)


# Solution

def specialFilter(nums):
    """Write a function that takes an array of numbers as input and returns
    the number of elements in the array that are greater than 10 and both
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    specialFilter([15, -73, 14, -15]) => 1
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """

    odd = []
    first_odd = []
    last_odd = []
    for i in nums:
        if i > 10 and str(i)[0] in "13579" and str(i)[-1] in "13579":
            odd.append(i)
            if i < 100:
                first_odd.append(i)
            if i > 100:
                last_odd.append(i)
    return len(odd)


print(specialFilter([15, -73, 14, -15]))
print(specialFilter([33, -2, -3, 45, 21, 109]))
    