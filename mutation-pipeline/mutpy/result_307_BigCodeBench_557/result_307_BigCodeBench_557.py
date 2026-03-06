import numpy as np
from difflib import SequenceMatcher
import matplotlib.pyplot as plt

def task_func(s_list, plot_path=None):
    if not isinstance(s_list, list) or not all(isinstance(s, str) for s in s_list):
        raise ValueError("s_list must be a list of strings.")
    
    if len(s_list) == 1:
        return [np.nan]
    
    avg_scores = []
    
    for i, s1 in enumerate(s_list):
        total_score = 0
        for j, s2 in enumerate(s_list):
            if i != j:
                score = SequenceMatcher(None, s1, s2).ratio()
                total_score += score
        avg_score = total_score / (len(s_list) - 1)
        avg_scores.append(avg_score)
    
    if plot_path:
        plt.figure(figsize=(10, 6))
        plt.bar(range(len(s_list)), avg_scores, tick_label=s_list)
        plt.xlabel('Strings')
        plt.ylabel('Average Similarity Score')
        plt.title('Average Similarity Scores of Strings')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig(plot_path)
        plt.close()
    
    return avg_scores

# Example usage:
# s_list = ['apple', 'apples', 'ape', 'app', 'april']
# avg_scores = task_func(s_list, 'similarity_plot.png')
# print(avg_scores)