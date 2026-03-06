import string
import matplotlib.pyplot as plt

def task_func(s):
    if not isinstance(s, str):
        raise ValueError("Input must be a string.")

    # Convert the string to lowercase to ensure case-insensitivity
    s = s.lower()

    # Initialize a dictionary to store the frequency of each letter
    letter_freq = {letter: 0 for letter in string.ascii_lowercase}

    # Count the frequency of each letter in the string
    for char in s:
        if char in letter_freq:
            letter_freq[char] += 1

    # Plotting the frequencies
    fig, ax = plt.subplots()
    ax.bar(letter_freq.keys(), letter_freq.values())
    ax.set_title('Letter Frequencies')
    ax.set_xlabel('Letters')
    ax.set_ylabel('Frequency')

    # Return the frequency dictionary and the Axes object
    return letter_freq, ax

# Example usage:
# s = 'This is a test string.'
# freqs, ax = task_func(s)
# plt.show()