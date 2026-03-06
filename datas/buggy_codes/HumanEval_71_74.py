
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
    # TODO: implement this function.
    # Create a list of all three sides
    sides = [a,b,c]
    # Sort the list in descending order
    sorted_sides = sorted(sides, reverse = True)
    # Calculate the area of the triangle
    area = 0.5*(sorted_sides[0]+sorted_sides[1])*sorted_sides[2]
    return round(area,2)

