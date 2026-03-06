
def triangle_area(a, b, c):
    '''
    Given the lengths of the three sides of a triangle. Return the area of
    the triangle rounded to 2 decimal points if the three sides form a valid triangle. 
    Otherwise return -1
    Three sides make a valid triangle when the sum of any two sides is greater 
    than the third side.
    Example:
    triangle_area(3, 4, 5) == 6.00
    triangle_area(1, 2, 10) == -1
    '''
    # check that all sides are positive numbers
    # using assert() just checks that they are numbers
    assert a > 0
    assert b > 0
    assert c > 0

    # check that all sides are different from each other
    assert a != b and a != c and b != c

    # check that the sum of any two sides is greater than the third side
    assert a + b > c or a + c > b or b + c > a

    # compute the area using Heron's formula
    p = (a + b + c) / 2
    area = math.sqrt(p * (p - a) * (p - b) * (p - c))

    # return the result rounded to 2 decimal points
    return round(area, 2)


#Missing corner cases and import error

