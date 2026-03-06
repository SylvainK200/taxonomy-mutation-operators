def task_func(num_groups=5, data_size=5, labels=None):
    import pandas as pd
    import matplotlib.pyplot as plt
    import numpy as np

    # Set a random seed for reproducibility
    np.random.seed(0)

    # Generate random data
    data = np.random.rand(data_size, num_groups)

    # Create a DataFrame from the random data
    if labels is None:
        labels = [f'Group{i+1}' for i in range(num_groups)]
    df = pd.DataFrame(data, columns=labels)

    # Plotting
    fig, ax = plt.subplots()
    df.plot(kind='bar', stacked=True, ax=ax)

    # Set labels and title
    ax.set_xlabel('Data Points')
    ax.set_ylabel('Values')
    ax.set_title('Stacked Bar Chart')

    # Save the plot to a file
    plot_filename = 'test_plot.png'
    plt.savefig(plot_filename)

    # Return the figure, DataFrame, and filename
    return fig, df, plot_filename

# Example usage
if __name__ == "__main__":
    fig, data, plot_filename = task_func(3, 3, ['A', 'B', 'C'])
    print(data)
    print(plot_filename)