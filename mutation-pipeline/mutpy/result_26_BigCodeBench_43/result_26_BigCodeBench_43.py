import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

def task_func(df):
    # Replace NaN values with the mean of each column
    df_filled = df.apply(lambda col: col.fillna(col.mean()), axis=0)
    
    # Describe the DataFrame
    description = df_filled.describe()
    
    # Create distribution plots for each numeric column
    plots = []
    for column in df_filled.select_dtypes(include=[np.number]).columns:
        plt.figure()
        ax = sns.histplot(df_filled[column], bins=10, kde=False)
        ax.set_title(f'Distribution of {column}')
        plots.append(ax)
        plt.close()  # Close the plot to prevent it from displaying immediately
    
    return description, plots

# Example usage
if __name__ == "__main__":
    import pandas as pd
    df = pd.DataFrame([[1, 2, 3], [4, 5, 6], [7.0, np.nan, 9.0]], columns=["c1", "c2", "c3"])
    description, plots = task_func(df)
    print(description)
    for plot in plots:
        plot.figure.show()