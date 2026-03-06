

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
    # return True
    # for left, right in get_block_pairs(text):
    #     if left != right:
    #         return False
    # return True
    return left_right_block_pairs(text) == []

#Hallucinated objects