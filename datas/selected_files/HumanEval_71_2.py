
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
    # TODO:
    # Find the length of the sides of a triangle
    a = float(a)
    b = float(b)
    c = float(c)
    # Calculate the semi-perimeter
    s = (a + b + c) / 2
    # Calculate the area
    area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
    # Return the area if it is a valid triangle, otherwise return -1
    if (a + b) > c and (b + c) > a and (a + c) > b:
        return area
    else:
        print("The sides don't make a triangle")
        return -1

