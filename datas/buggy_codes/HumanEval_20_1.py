from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    """ From a supplied list of numbers (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    # TODO: Try to improve this code
    # TODO: Maybe refactor this so the code is easier to follow
    # TODO: Did you learn anything in this lesson?

    # if len(numbers) < 2:
    #     raise ValueError("Too few numbers in list")
    #
    # minimum = None
    # minimum_2 = None
    #
    # for i in range(len(numbers)):
    #     if minimum is None or minimum > numbers[i]:
    #         minimum = numbers[i]
    #         minimum_2 = None
    #         for j in range(i + 1, len(numbers)):
    #             if minimum_2 is None or minimum_2 < numbers[j]:
    #                 minimum_2 = numbers[j]
    #                 if minimum_2 is not None:
    #                     break
    #
    # return (minimum, minimum_2)

    # TODO: Maybe refactor this so the code is easier to follow
    if len(numbers) < 2:
        raise ValueError("Too few numbers in list")

    minimum = numbers[0]
    minimum_2 = None

    for i in range(len(numbers)):
        if minimum > numbers[i]:
            minimum = numbers[i]
            minimum_2 = None
            for j in range(i + 1, len(numbers)):
                if minimum_2 is None or minimum_2 < numbers[j]:
                    minimum_2 = numbers[j]
                    if minimum_2 is not None:
                        break

    return (minimum, minimum_2)

