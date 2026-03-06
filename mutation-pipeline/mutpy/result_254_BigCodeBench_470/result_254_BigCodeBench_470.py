import matplotlib.pyplot as plt
def task_func(myList):
    # Create a figure and an axes.
    fig, ax = plt.subplots()

    # Calculate the range of the data.
    min_val = min(myList)
    max_val = max(myList)

    # Create bins that align with integer values.
    bins = np.arange(min_val - 0.5, max_val + 1.5, 1)

    # Plot the histogram.
    ax.hist(myList, bins=bins, edgecolor='black')

    # Set the labels and title.
    ax.set_xlabel('Value')
    ax.set_ylabel('Frequency')
    ax.set_title('Histogram of Values')

    # Return the Axes object.
    return ax

# Example usage:
# myList = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
# ax = task_func(myList)
# plt.show()