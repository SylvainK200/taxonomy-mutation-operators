
def specialFilter(nums):
    """Write a function that takes an array of numbers as input and returns 
    the number of elements in the array that are greater than 10 and both 
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    specialFilter([15, -73, 14, -15]) => 1 
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """
    #we need to use the list comprehension and the lambda function to filter
    #our list of numbers
    oddList = list(filter(lambda x: x % 2 == 1, nums))
    greaterThanTen = list(filter(lambda x: x > 10, nums))
    return len(greaterThanTen)

