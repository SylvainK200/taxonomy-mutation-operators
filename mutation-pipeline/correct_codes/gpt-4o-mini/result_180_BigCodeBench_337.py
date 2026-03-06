def task_func(df, group_col, value_col):
    import pandas as pd
    
    # Check if the value column contains numeric data
    if not pd.api.types.is_numeric_dtype(df[value_col]):
        raise TypeError(f"The '{value_col}' column must contain numeric values.")
    
    # Group the data by the specified column and calculate mean and standard deviation
    grouped = df.groupby(group_col)[value_col].agg(['mean', 'std']).reset_index()

    # Create the bar chart
    fig, ax = plt.subplots()
    bars = ax.bar(grouped[group_col], grouped['mean'], yerr=grouped['std'], color=[COLORS[i % len(COLORS)] for i in range(len(grouped))], capsize=5)

    # Set the title and labels
    ax.set_title(f"Bar chart of {value_col} by {group_col}")
    ax.set_xlabel(group_col)
    ax.set_ylabel(value_col)

    # Return the Axes object
    return ax