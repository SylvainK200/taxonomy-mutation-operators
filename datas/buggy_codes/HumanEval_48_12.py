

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
    forwards, backwards = deque(text.lower()), deque()
    while forwards:  # O(n)
        char = forwards.popleft()
        if char.isalnum():
            backwards.appendleft(char.lower())  # O(1)
    return forwards == backwards
