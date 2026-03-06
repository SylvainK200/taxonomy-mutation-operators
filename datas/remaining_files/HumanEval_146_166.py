
def specialFilter(nums):
    """Write a function that takes an array of numbers as input and returns 
    the number of elements in the array that are greater than 10 and both 
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    specialFilter([15, -73, 14, -15]) => 1 
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """
    filtered = []
    for num in nums:
        if len(str(num)) > 1:
            #NOTE: the only difference between this and the previous function lies here.
            if str(num)[0] == "-" and str(num)[-1] in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
                filtered.append(num)
    return len(filtered)


# Misinterpretation