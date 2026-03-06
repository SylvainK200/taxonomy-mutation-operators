
def is_bored(S):
    """
    You'll be given a string of words, and your task is to count the number
    of boredoms. A boredom is a sentence that starts with the word "I".
    Sentences are delimited by '.', '?' or '!'.
   
    For example:
    >>> is_bored("Hello world")
    0
    >>> is_bored("The sky is blue. The sun is shining. I love this weather")
    1
    """
    assert '.' in S, "The S must contain exactly one delimiter."
    assert S[S.find('.')+1:].count('I') >= 1, "The S must start with 'I'."

    return S.count('I')

