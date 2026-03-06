import pandas as pd
def task_func(df, items=None, locations=None):
    # Check if the input is a DataFrame
    if not isinstance(df, pd.DataFrame):
        raise ValueError("The input 'df' must be a pandas DataFrame.")
    
    # Check if required columns are present
    if 'Item' not in df.columns or 'Location' not in df.columns:
        raise ValueError("The DataFrame must contain 'Item' and 'Location' columns.")
    
    # Set default items and locations if not provided
    if items is None:
        items = ['apple', 'banana', 'grape', 'orange', 'pineapple']
    if locations is None:
        locations = ['store1', 'store2', 'store3', 'store4', 'store5']
    
    # Filter the DataFrame based on the specified items and locations
    filtered_df = df[df['Item'].isin(items) & df['Location'].isin(locations)]
    
    # Create a pivot table to count occurrences of each item per location
    pivot_table = filtered_df.pivot_table(index='Location', columns='Item', aggfunc='size', fill_value=0)
    
    # Plot the bar chart
    ax = pivot_table.plot(kind='bar', stacked=True, figsize=(10, 6))
    ax.set_title('Item Distribution by Location')
    ax.set_xlabel('Location')
    ax.set_ylabel('Count')
    ax.legend(title='Item')
    
    # Show the plot
    plt.tight_layout()
    plt.show()
    
    return ax