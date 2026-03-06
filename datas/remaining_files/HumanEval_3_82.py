from typing import List


def below_zero(operations: List[int]) -> bool:
    """ You're given a list of deposit and withdrawal operations on a bank account that starts with
    zero balance. Your task is to detect if at any point the balance of account fallls below zero, and
    at that point function should return True. Otherwise it should return False.
    >>> below_zero([1, 2, 3])
    False
    >>> below_zero([1, 2, -4, 5])
    True
    """
    banks = []
    for index, number in enumerate(operations):
        if index % 2 == 0:
            banks.append(banks.append(number))
        else:
            banks.append(-number)
    if sum(banks) < 0:
        return True
    else:
        return False

# Misunderstanding error

