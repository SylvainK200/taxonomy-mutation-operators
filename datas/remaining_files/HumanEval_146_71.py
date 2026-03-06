
def specialFilter(nums):
    """Write a function that takes an array of numbers as input and returns 
    the number of elements in the array that are greater than 10 and both 
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    specialFilter([15, -73, 14, -15]) => 1 
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """
    odd = 0
    for num in nums:
        if num < 10:
            odd += 1
        else:
            if num % 10 % 2 == 1:
                odd += 1
    return odd

specialFilter([-23, -15, 32, -19, 15, 7, -15, 14])

# Misinterpretation