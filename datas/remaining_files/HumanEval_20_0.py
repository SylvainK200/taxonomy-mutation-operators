from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    """ From a supplied list of numbers (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    numbers_copy = numbers[:]
    numbers = sorted(numbers)
    flag = True
    i = 0
    while flag:
        if numbers_copy[i] < numbers[i]:
            #length = numbers.index(numbers_copy[i])
            #del numbers_copy[length]
            flag = False
        i += 1
    return min(numbers_copy), max(numbers_copy)

# Misinterpretation
# Assertion error

