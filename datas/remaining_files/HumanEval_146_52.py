
def specialFilter(nums):
    """Write a function that takes an array of numbers as input and returns 
    the number of elements in the array that are greater than 10 and both 
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    specialFilter([15, -73, 14, -15]) => 1 
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """
    # Your code here
    count = 0
    for x in nums:
        if x < 10 or (x % 10 == 0) or (x % 10 == 1) or (x % 10 == 2) or (x % 10 == 3) or (x % 10 == 4) or (x % 10 == 5) or (x % 10 == 6) or (x % 10 == 7) or (x % 10 == 8) or (x % 10 == 9):
            pass
        else:
            count += 1 
    return count


# Misinterpretation