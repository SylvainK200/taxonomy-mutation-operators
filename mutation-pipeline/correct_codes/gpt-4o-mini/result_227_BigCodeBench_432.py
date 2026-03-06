import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency

def task_func(df1, df2, column1="feature1", column2="feature2"):
    # Merge the dataframes on 'id'
    merged_df = pd.merge(df1, df2, on='id')
    
    # Create a contingency table
    contingency_table = pd.crosstab(merged_df[column1], merged_df[column2])
    
    # Perform the chi-square test
    chi2, p, dof, expected = chi2_contingency(contingency_table)
    
    # Plot the heatmap
    plt.figure(figsize=(8, 6))
    heatmap = sns.heatmap(contingency_table, annot=True, cmap='YlGnBu', fmt='d')
    plt.title('Contingency Table Heatmap')
    plt.xlabel(column2)
    plt.ylabel(column1)
    
    # Return the p-value and the heatmap
    return p, heatmap

# Example usage:
# import pandas as pd
# df1 = pd.DataFrame({'id': [1, 2, 3], 'feature1': ['A', 'B', 'A']})
# df2 = pd.DataFrame({'id': [1, 2, 3], 'feature2': ['X', 'Y', 'X']})
# p_value, heatmap = task_func(df1, df2)
# print(p_value)