
def generate_integers(a, b):
    """
    Given two positive integers a and b, return the even digits between a
    and b, in ascending order.

    For example:
    generate_integers(2, 8) => [2, 4, 6, 8]
    generate_integers(8, 2) => [2, 4, 6, 8]
    generate_integers(10, 14) => []
    """
    result = []
    if a <= b:
        for i in range(a,b+1):
            if i % 2 == 0:
                result.append(i)
    return result


# Missing corner cases
# Multi mutation operations adding some operations
# Solution


def generate_integers(a, b):
    """
    Given two positive integers a and b, return the even digits between a
    and b, in ascending order.

    For example:
    generate_integers(2, 8) => [2, 4, 6, 8]
    generate_integers(8, 2) => [2, 4, 6, 8]
    generate_integers(10, 14) => []
    """
    result = []
    if a < 10 and b < 10:
        for i in range(min(a,b), max(a,b)+1):
            if i % 2 == 0:
                result.append(i)
    return result

print(generate_integers(2, 8))
print(generate_integers(8, 2))
print(generate_integers(10, 14))