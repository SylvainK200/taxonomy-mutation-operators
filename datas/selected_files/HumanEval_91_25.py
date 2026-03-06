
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
    boredoms = 0
    while S:
        if S[0:4] == "I am":
            S = S[4:]
        elif S[0:4] == "I’m":
            S = S[4:]
        elif S[0:3] == "I’ve":
            S = S[3:]
        elif S[0:3] == "I'm":
            S = S[3:]
        elif S[0:3] == "I’ve":
            S = S[3:]
        elif S[0:2] == "I’":
            S = S[2:]
        elif S[0:2] == "I’":
            S = S[2:]
        elif S[0:3] == "I have":
            S = S[3:]
        elif S[0:3] == "I’ve":
            S = S[3:]
        elif S[0:2] == "I’":
            S = S[2:]
        elif S[0:2] == "I’":
            S = S[2:]
        elif S[0:3] == "I have":
            S = S[3:]
        elif S[0:2] == "I'":
            S = S[2:]
        elif S[0:2] == "I'":
            S = S[2:]
        elif S[0:3] == "I’ve":
            S = S[3:]
        elif S[0:2] == "I'":
            S = S[2:]
        elif S[0:3] == "I'm":
            S = S[3:]
        elif S[0:3] == "I've":
            S = S[3:]
        elif S[0:2] == "I'":
            S = S[2:]
        elif S[0:3] == "I’ve":
            S = S[3:]
        elif S[0:4] == "I'll":
            S = S[4:]
        el