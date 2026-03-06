from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    """ From a supplied list of numbers (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    # Find the absolute and relative differences from each element to the others.
    abs_diff = [abs(x - y) for x in numbers for y in numbers if x != y]
    rel_diff = [abs_diff[x] / (numbers[x] if numbers[x] != 0 else 1) for x in range(len(numbers))]
    # Find indices of the two numbers.
    indices = [i for i in range(len(numbers)) if rel_diff[i] == min(rel_diff)]
    return (numbers[indices[0]], numbers[indices[1]])
    # return(min(numbers), max(numbers))

