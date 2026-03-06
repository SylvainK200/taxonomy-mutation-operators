from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    """ From a supplied list of numbers (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    assert len(numbers) >= 2, "You can't have <= 1 numbers to find the closest to!"
    minimum = min(numbers)
    maximum = max(numbers)
    minimum_index = numbers.index(minimum)
    maximum_index = numbers.index(maximum)
    if minimum_index < maximum_index:
        return (minimum, maximum)
    else:
        return (maximum, minimum)

