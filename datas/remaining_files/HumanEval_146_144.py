
def specialFilter(nums):
    """Write a function that takes an array of numbers as input and returns 
    the number of elements in the array that are greater than 10 and both 
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    specialFilter([15, -73, 14, -15]) => 1 
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """
    odd = []
    for element in nums:
        first = int(element[0])
        last = int(element[-1])
        if first % 2 != 0:
            if last % 2 != 0:
                odd.append(element)
    return len(odd)

# solution : Multimutation operations : two casting and conditional statement insertion



def specialFilter(nums):
    """Write a function that takes an array of numbers as input and returns
    the number of elements in the array that are greater than 10 and both
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    specialFilter([15, -73, 14, -15]) => 1
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """
    odd = []
    for element in nums:
        if element > 10:
            first = int(str(element)[0])
            last = int(str(element)[-1])
            if first % 2 != 0:
                if last % 2 != 0:
                    odd.append(element)
    return len(odd)


print(specialFilter([15, -73, 14, -15]))
print(specialFilter([33, -2, -3, 45, 21, 109]))
