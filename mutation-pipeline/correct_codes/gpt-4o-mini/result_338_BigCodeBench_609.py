import pandas as pd
import matplotlib.pyplot as plt
from itertools import combinations
from random import sample

def task_func(df, tuples, n_plots):
    # Remove rows that match any of the tuples
    for t in tuples:
        # Create a boolean mask for rows that match the tuple
        mask = (df == pd.Series(t, index=df.columns)).all(axis=1)
        # Drop those rows from the DataFrame
        df = df[~mask]

    # Get all combinations of two columns
    column_combinations = list(combinations(df.columns, 2))
    
    # Randomly sample up to n_plots combinations
    selected_combinations = sample(column_combinations, min(n_plots, len(column_combinations)))
    
    # Generate scatter plots for the selected combinations
    plots = []
    for col_pair in selected_combinations:
        fig, ax = plt.subplots()
        df.plot.scatter(x=col_pair[0], y=col_pair[1], ax=ax)
        plots.append((col_pair, fig))
    
    return df, plots

# Example usage
if __name__ == "__main__":
    import numpy as np
    df = pd.DataFrame(np.random.rand(10, 5), columns=['A', 'B', 'C', 'D', 'E'])
    tuples = [(0.1, 0.2, 0.3, 0.4, 0.5)]
    modified_df, plots = task_func(df, tuples, 3)
    for col_pair, fig in plots:
        print(f"Plot for columns: {col_pair}")
        plt.show(fig)