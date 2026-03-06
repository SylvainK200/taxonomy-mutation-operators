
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
    import re
    if not S:
        return 0
    count = 0
    pattern = r'(I\s[^.?!]+)'
    for sentence in re.findall(pattern, S):
        count += 1
    return count
print(is_bored("Hello world"))
print(is_bored("The sky is blue. The sun is shining. I love this weather"))