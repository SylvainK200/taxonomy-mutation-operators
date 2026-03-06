
def select_words(s, n):
    """Given a string s and a natural number n, you have been tasked to implement 
    a function that returns a list of all words from string s that contain exactly 
    n consonants, in order these words appear in the string s.
    If the string s is empty then the function should return an empty list.
    Note: you may assume the input string contains only letters and spaces.
    Examples:
    select_words("Mary had a little lamb", 4) ==> ["little"]
    select_words("Mary had a little lamb", 3) ==> ["Mary", "lamb"]
    select_words("simple white space", 2) ==> []
    select_words("Hello world", 4) ==> ["world"]
    select_words("Uncle sam", 3) ==> ["Uncle"]
    """
    # Solution:
    # 1) Get all words from string s.
    # 2) Filter only words that match the criteria.
    # 3) Return the resulting list.
    
    words = s.split(' ')
    
    def has_n_consonants(word):
        return sum(1 for c in word if c not in [a for a in 'bcdfghjklmnpqrstvwxyz']) == n
    
    return list(filter(has_n_consonants, words))

print(select_words("Mary had a little lamb", 4))
# Multi mutation operator : from c not in -> to c in , and applying lower() on word variable

def select_words(s, n):
    """Given a string s and a natural number n, you have been tasked to implement
    a function that returns a list of all words from string s that contain exactly
    n consonants, in order these words appear in the string s.
    If the string s is empty then the function should return an empty list.
    Note: you may assume the input string contains only letters and spaces.
    Examples:
    select_words("Mary had a little lamb", 4) ==> ["little"]
    select_words("Mary had a little lamb", 3) ==> ["Mary", "lamb"]
    select_words("simple white space", 2) ==> []
    select_words("Hello world", 4) ==> ["world"]
    select_words("Uncle sam", 3) ==> ["Uncle"]
    """
    # Solution:
    # 1) Get all words from string s.
    # 2) Filter only words that match the criteria.
    # 3) Return the resulting list.

    words = s.split(' ')

    def has_n_consonants(word):
        return sum(1 for c in word.lower() if c  in [a for a in 'bcdfghjklmnpqrstvwxyz']) == n

    return list(filter(has_n_consonants, words))


# print(select_words("Mary had a little lamb", 4))
# print(select_words("Mary had a little lamb", 3))
# print(select_words("simple white space", 2))
# print(select_words("Hello world", 4))
# print(select_words("Uncle sam", 3))