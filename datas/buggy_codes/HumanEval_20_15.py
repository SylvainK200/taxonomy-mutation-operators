from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    """ From a supplied list of numbers (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    # The list may have one or two items. If it has one item, we'll just return the
    # item as both are the same value
    if len(numbers) == 1:
        return numbers[0], numbers[0]

    # if there are 2 items, we'll return the 2 items in order
    if len(numbers) == 2:
        return min(numbers), max(numbers)

    # now we'll sort the list
    numbers.sort()

    # we need to keep track of the index of the first and the last element in the sorted list
    first_number_idx = 0
    last_number_idx = len(numbers) - 1

    # continue running until we've reached the end of the list
    while first_number_idx < last_number_idx:
        first_number = numbers[first_number_idx]
        last_number = numbers[last_number_idx]
        # check if the current first number is closer than the current last number
        if abs(first_number) < abs(last_number):
            # if it is, the current first number is our winner
            return first_number, last_number

        # otherwise, the current last number is our winner
        return last_number, first_number

    # if we're here, we have reached the end of the list
    return numbers[0], numbers[1]

