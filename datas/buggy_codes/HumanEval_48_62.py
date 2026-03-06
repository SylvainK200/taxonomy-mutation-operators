

def is_palindrome(text: str):
    """
    Checks if given string is a palindrome
    >>> is_palindrome('')
    True
    >>> is_palindrome('aba')
    True
    >>> is_palindrome('aaaaa')
    True
    >>> is_palindrome('zbcd')
    False
    """
    for_first = []
    for_last = []
    for char in text:
        for_first.append(text.index(char))
        for_last.append(text.rindex(char))
    if max(for_first) >= min(for_last):
        return True
    return False
