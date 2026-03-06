import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def task_func(students=["Alice", "Bob", "Charlie", "David", "Eve"], seed=42):
    """
    Generate random scores for a given list of students, sort these scores in ascending order,
    and return both the scores and a bar plot of these scores.

    Parameters:
    students (list of str): List of student names.
    seed (int): Seed for the random number generator. Default is 42.

    Returns:
    DataFrame: A pandas DataFrame with columns 'Student' and 'Score', sorted by 'Score'.
    Axes: A matplotlib Axes object containing the bar plot of scores.
    """
    # Set the random seed for reproducibility
    np.random.seed(seed)
    
    # Generate random scores for each student
    scores = np.random.randint(0, 100, size=len(students))
    
    # Create a DataFrame with the students and their scores
    df = pd.DataFrame({'Student': students, 'Score': scores})
    
    # Sort the DataFrame by scores in ascending order
    df_sorted = df.sort_values(by='Score').reset_index(drop=True)
    
    # Plot the scores
    ax = df_sorted.plot(kind='bar', x='Student', y='Score', legend=False)
    plt.title('Student Scores')
    plt.ylabel('Score')
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Return the sorted DataFrame and the plot
    return df_sorted, ax

# Example usage
scores, plot = task_func()
print(scores)
plt.show()