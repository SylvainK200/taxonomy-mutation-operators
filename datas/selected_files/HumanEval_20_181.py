from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    """ From a supplied list of numbers (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    min_difference_a = min_difference_b = 0
    min_difference_a_i = min_difference_b_i = 0
    # find smallest difference
    for i in range(len(numbers) - 1):
        difference = numbers[i + 1] - numbers[i]
        if difference < min_difference_a:
            min_difference_b = min_difference_a
            min_difference_a = difference
            min_difference_a_i = i
        elif difference < min_difference_b:
            min_difference_b = difference
            min_difference_b_i = i
    return (numbers[min_difference_a_i], numbers[min_difference_b_i])

