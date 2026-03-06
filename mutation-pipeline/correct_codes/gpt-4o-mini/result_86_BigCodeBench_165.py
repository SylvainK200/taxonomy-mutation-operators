def task_func(num_rows=5, rand_range=(0, 100)):
    import pandas as pd
    import matplotlib.pyplot as plt
    from random import randint

    # Create a DataFrame with random integers for categories 'A' through 'E'
    data = {
        'A': [randint(rand_range[0], rand_range[1]) for _ in range(num_rows)],
        'B': [randint(rand_range[0], rand_range[1]) for _ in range(num_rows)],
        'C': [randint(rand_range[0], rand_range[1]) for _ in range(num_rows)],
        'D': [randint(rand_range[0], rand_range[1]) for _ in range(num_rows)],
        'E': [randint(rand_range[0], rand_range[1]) for _ in range(num_rows)],
    }
    df = pd.DataFrame(data)

    # Plot the DataFrame using a stacked bar chart
    ax = df.plot(kind='bar', stacked=True, figsize=(10, 6))

    # Set labels and title
    ax.set_xlabel('Index')
    ax.set_ylabel('Value')
    ax.set_title('Stacked Bar Chart of Random Values')

    # Get the current figure
    fig = ax.get_figure()

    # Show the plot
    plt.show()

    # Return the figure object
    return fig

# Example usage
fig = task_func(num_rows=3, rand_range=(10, 50))