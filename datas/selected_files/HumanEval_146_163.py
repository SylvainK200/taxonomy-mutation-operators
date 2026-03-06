
def specialFilter(nums):
    """Write a function that takes an array of numbers as input and returns 
    the number of elements in the array that are greater than 10 and both 
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    specialFilter([15, -73, 14, -15]) => 1 
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """
    odd_digits = 0
    flag = 0
    if len(nums) == 0:
        return odd_digits
    for num in nums:
        num_length = len(str(num))
        if (num> 10) and (str(num)[0]!=str(num)[num_length-1]) and (str(num)[0]%2!=0) and (str(num)[1]%2!=0):
            flag = 1
            odd_digits += 1
    if flag == 1:
        print(odd_digits)
        return odd_digits
    else:
        print("0")
        return 0
