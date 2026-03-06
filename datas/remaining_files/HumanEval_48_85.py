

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
    str = ""
    for i in text:
        if is_letter(i):
            str += i
    if str == str[::-1]:
        return True
    return False

# Hallucinated objects

