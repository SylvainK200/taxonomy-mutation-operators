from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    """ From a supplied list of numbers (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    # TODO: Take a list of at least two floats and return the closest two numbers in order.

    # TODO: sort the list of numbers
    numbers.sort()

    # TODO: get the first and last number in the sorted list
    first_number = numbers[0]
    last_number = numbers[-1]

    # TODO: subtract the last number from the first number and store the result
    difference = first_number - last_number

    # TODO: find the absolute value of the difference and store it
    abs_difference = abs(difference)

    # TODO: initiliaze the smallest_difference and second_smallest_difference variables
    smallest_difference = abs_difference
    second_smallest_difference = abs_difference

    # TODO: initialize the first_smallest_difference and second_smallest_difference values
    first_smallest_difference = first_number
    second_smallest_difference = first_number

    # TODO: Loop through the numbers, find the closest two, and store the smallest difference between them
    for number in numbers:
        difference = first_number - number

        abs_difference = abs(difference)

        if abs_difference < smallest_difference:
            second_smallest_difference = smallest_difference
            smallest_difference = abs_difference
            second_smallest_difference = first_smallest_difference
            first_smallest_difference = number

        elif abs_difference < second_smallest_difference:
            second_smallest_difference = abs_difference
            second_smallest_difference = number

        else:
            continue

    # TODO: Return the two closest numbers, the first and the second number to go with the smaller difference
    return first_smallest_difference, second_smallest_difference

