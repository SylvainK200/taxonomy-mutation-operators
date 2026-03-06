import re
import matplotlib.pyplot as plt
import pandas as pd

def task_func(df):
    # Check if the DataFrame is empty or lacks the required columns
    if df.empty or not all(column in df.columns for column in ['Title', 'Views', 'Likes']):
        fig, ax = plt.subplots()
        ax.set_title('No data available')
        return ax

    # Filter titles containing "how" or "what" (case insensitive)
    pattern = re.compile(r'\b(how|what)\b', re.IGNORECASE)
    filtered_df = df[df['Title'].apply(lambda x: bool(pattern.search(x)))]

    # Check if there are any matching titles
    if filtered_df.empty:
        fig, ax = plt.subplots()
        ax.set_title('No matching titles')
        return ax

    # Calculate like ratios
    filtered_df['Like Ratio'] = filtered_df['Likes'] / filtered_df['Views']

    # Plot the like ratios
    fig, ax = plt.subplots()
    ax.bar(filtered_df['Title'], filtered_df['Like Ratio'])
    ax.set_xlabel('Video Title')
    ax.set_ylabel('Like Ratio')
    ax.set_title('Like Ratios for Videos with "How" or "What" in Title')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()

    return ax

# Example usage:
# data = {'Title': ['How to code', 'What is Python', 'Tutorial'], 'Views': [1500, 1200, 1000], 'Likes': [150, 300, 100]}
# df = pd.DataFrame(data)
# ax = task_func(df)
# plt.show()