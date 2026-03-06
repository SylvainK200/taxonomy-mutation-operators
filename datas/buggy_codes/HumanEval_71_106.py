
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
    # Decimal places needed to round 2
    decimal_places = 2
    # ensure that the input sides form a valid triangle
    if ((a + b < c) or (a + c < b) or (b + c < a)):
        return -1.0
    else:
        # calculate and return the area of the triangle
        # 1/2 the area of the triangle is the product of two sides
        # and the sum of the two sides is the third side
        # you can use math.sqrt, but it is a slower process than the ** 2
        semi_perimeter = (a + b + c) / 2
        area = math.sqrt(semi_perimeter * (semi_perimeter - a) * (semi_perimeter - b) * (semi_perimeter - c))
        return round(area, decimal_places)

