import re
import collections

def task_func(string, patterns=['nnn', 'aaa', 'sss', 'ddd', 'fff']):
    # Validate input types
    if not isinstance(string, str):
        raise TypeError("The input string must be of type str.")
    if not isinstance(patterns, list) or not all(isinstance(p, str) for p in patterns):
        raise TypeError("Patterns must be a list of strings.")
    
    # Initialize a dictionary to store the counts of each pattern
    pattern_counts = collections.defaultdict(int)
    
    # Iterate over each pattern and count its occurrences in the string
    for pattern in patterns:
        # Use re.findall to find all non-overlapping occurrences of the pattern
        matches = re.findall(re.escape(pattern), string)
        pattern_counts[pattern] = len(matches)
    
    return dict(pattern_counts)

# Example usage
print(task_func("nnnaaaasssdddeeefffggg"))  # {'nnn': 1, 'aaa': 1, 'sss': 1, 'ddd': 1, 'fff': 1}
print(task_func('asdfasdfasdfasdaaaaf', patterns=['a', 'asdf']))  # {'a': 8, 'asdf': 3}
print(task_func('123kajhdlkfah12345k,jk123', patterns=['123', '1234']))  # {'123': 3, '1234': 1}