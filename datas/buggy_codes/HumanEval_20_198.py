from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    """ From a supplied list of numbers (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    _numbers = sorted(numbers)
    numbers_of_length = len(_numbers)

    if numbers_of_length < 2:
        raise ValueError("List must have at least two elements to perform selection")

    if numbers_of_length == 2:
        return (min(_numbers), max(_numbers))

    if numbers_of_length == 3:
        if _numbers[0] > _numbers[1]:
            return (min(_numbers), max(_numbers))
        else:
            return (max(_numbers), min(_numbers))

    return (min(_numbers[0], _numbers[1]), max(_numbers[0], _numbers[1]))

