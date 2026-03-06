## Take a look on this one, it need may be to find the function
# in numpy that helps to move from a list index to a tuple of index in a matrix

from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    """ From a supplied list of numbers (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>> find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    # TODO: make this function work with any n >= 2 supplied numbers
    print(numbers)
    gap1 = list()
    gap2 = list()
    gap3 = list()
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i < j:
                gap1.append(numbers[i] - numbers[j])

    for i in range(len(gap1)):
        for j in range(len(gap1)):
            if i < j:
                gap2.append(gap1[i] - gap1[j])

    for i in range(len(gap2)):
        for j in range(len(gap2)):
            if i < j:
                gap3.append(gap2[i] - gap2[j])

    #print(numbers)
    d1 = min(gap3)
    index1 = gap3.index(d1)
    print(f'Closest: {numbers[index1]} and {numbers[index1+1]}')
    #print(numbers[index1] - numbers[index1+1])
    #print(numbers[index1] - numbers[index1+2])
    d2 = min(gap3)
    index2 = gap3.index(d2)
    #print(numbers[index2] - numbers[index2+1])
    #print(numbers[index2] - numbers[index2+2])

    return (numbers[index1], numbers[index1+1])

