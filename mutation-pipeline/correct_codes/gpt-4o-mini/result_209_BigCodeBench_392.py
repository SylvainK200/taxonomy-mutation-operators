import pandas as pd

def task_func(df, group_col, value_col, group_name):
    # Check if the group_name exists in the group_col
    if group_name not in df[group_col].values:
        raise ValueError(f"The group '{group_name}' does not exist in the DataFrame.")
    
    # Filter the DataFrame for the specified group_name
    group_data = df[df[group_col] == group_name]
    
    # Create a bar plot
    fig, ax = plt.subplots()
    ax.bar(group_data[group_col], group_data[value_col], color=COLORS[0])  # Use the first color for simplicity
    
    # Set the title and labels
    ax.set_title(f'Bar chart of {value_col} for {group_name}')
    ax.set_xlabel(group_col)
    ax.set_ylabel(value_col)
    
    return ax

# Example usage:
# df = pd.DataFrame({'Group': ['A', 'B', 'C'], 'Value': [10, 20, 30]})
# ax = task_func(df, 'Group', 'Value', 'B')
# plt.show()