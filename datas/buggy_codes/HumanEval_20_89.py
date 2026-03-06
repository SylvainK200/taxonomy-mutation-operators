from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    """ From a supplied list of numbers (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    length = len(numbers)
    if length < 2:
        raise ValueError("List must contain at least two numbers")
    max_element = max(numbers)
    min_element = min(numbers)
    numbers.sort()
    if abs(numbers[0] - numbers[1]) > abs(max_element - min_element):
        return (max_element, min_element)
    else:
        return (numbers[0], numbers[1])

