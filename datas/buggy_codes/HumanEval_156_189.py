
def int_to_mini_roman(number):
    """
    Given a positive integer, obtain its roman numeral equivalent as a string,
    and return it in lowercase.
    Restrictions: 1 <= num <= 1000

    Examples:
    >>> int_to_mini_roman(19) == 'xix'
    >>> int_to_mini_roman(152) == 'clii'
    >>> int_to_mini_roman(426) == 'cdxxvi'
    """
    # special case 0:
    if number == 0:
        return ''

    # special case 1:
    if number == 1:
        return 'i'

    # special case 2:
    if number == 2:
        return 'ii'

    # special case 5:
    if number == 5:
        return 'v'

    # special case 8:
    if number == 8:
        return 'b'

    # special case 10:
    if number == 10:
        return 'x'

    # special case 40:
    if number == 40:
        return 'xx'

    # special case 50:
    if number == 50:
        return 'l'

    # special case 80:
    if number == 80:
        return 'cc'

    # special case 100:
    if number == 100:
        return 'c'

    # special case 500:
    if number == 500:
        return 'd'

    # special case 1000:
    if number == 1000:
        return 'm'

    # default logic:
    result = ''
    while number > 0:
        if number >= 1000:
            number -= 1000
            result += 'm'
        elif number >= 500:
            number -= 500
            result += 'd'
        elif number >= 100:
            number -= 100
            result += 'c'
        elif number >= 50:
            number -= 50
            result += 'l'
        elif number >= 10:
            number -= 10
            result += 'x'
        elif number >= 5:
            number -= 5
            result += 'v'
        elif number >= 4:
            number -= 4
            result += 'i'
        elif number >= 1:
            number -= 1
            result += 'i'
    return result[::-1]

