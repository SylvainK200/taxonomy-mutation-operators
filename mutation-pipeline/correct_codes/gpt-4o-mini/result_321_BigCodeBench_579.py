import unicodedata
import csv
from collections import Counter
import matplotlib.pyplot as plt

def task_func(csv_file):
    try:
        # Step 1: Read the CSV file and extract text data
        with open(csv_file, newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            text_data = ' '.join([' '.join(row) for row in reader])

        # Step 2: Normalize the text to ASCII
        normalized_text = unicodedata.normalize('NFKD', text_data).encode('ascii', 'ignore').decode('ascii')

        # Step 3: Tokenize the text into words and count their frequencies
        words = normalized_text.split()
        word_counts = Counter(words)

        # Step 4: Identify the 10 most common words
        most_common_words = word_counts.most_common(10)

        # Step 5: Create a bar plot using matplotlib
        words, counts = zip(*most_common_words)
        fig, ax = plt.subplots()
        ax.bar(words, counts)
        ax.set_xlabel('Words')
        ax.set_ylabel('Frequencies')
        ax.set_title('Top 10 Most Common Words')
        plt.xticks(rotation=45)
        plt.tight_layout()

        # Step 6: Return the plot and the list of the 10 most common words with their frequencies
        return ax, most_common_words

    except FileNotFoundError:
        raise FileNotFoundError(f"The file {csv_file} was not found.")
    except IOError:
        raise IOError(f"An error occurred while reading the file {csv_file}.")

# Example usage:
# ax, most_common_words = task_func('your_file.csv')
# plt.show()  # To display the plot