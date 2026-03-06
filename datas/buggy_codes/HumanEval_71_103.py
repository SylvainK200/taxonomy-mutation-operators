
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
    # Get the maximum length of the three sides
    sides = [a, b, c]
    sides.remove(max(sides))
    # For each side, if it does not equal the sum of the other two sides, then
    # the three sides don't form a triangle
    for i in range(len(sides)):
        if sides[i] < sides[0] + sides[1]:
            return -1
    # Once a triangle is formed, calculate the area
    area = 1/2 * (a*b)
    return round(area, 2)
