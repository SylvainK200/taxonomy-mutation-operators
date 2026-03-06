import wikipedia
from wordcloud import WordCloud
import matplotlib.pyplot as plt

def task_func(page_title):
    """
    Create a word cloud from the text of a Wikipedia page.

    Parameters:
    page_title (str): The title of the Wikipedia page.

    Returns:
    matplotlib.axes.Axes: The Axes object of the plotted data. Is None if there is no wikipedia page with the title given as input.
    """
    try:
        # Fetch the content of the Wikipedia page
        page_content = wikipedia.page(page_title).content
    except wikipedia.exceptions.PageError:
        # Return None if the page does not exist
        print(f"No Wikipedia page found for title: {page_title}")
        return None
    except wikipedia.exceptions.DisambiguationError as e:
        # Handle disambiguation pages
        print(f"Disambiguation page found. Options are: {e.options}")
        return None

    # Generate a word cloud
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(page_content)

    # Plot the word cloud
    plt.figure(figsize=(10, 5))
    ax = plt.gca()
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.show()

    return ax

# Example usage:
# ax = task_func('Python (programming language)')