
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
    s_list = s.split(" ")
    s_list = [i for i in s_list if i != ""]
    con_dict = get_num_of_consonants(s_list)
    your_list = []
    for each_word in s_list:
        if (con_dict.get(len(each_word), -1)) == n:
            your_list.append(each_word)
    return your_list
