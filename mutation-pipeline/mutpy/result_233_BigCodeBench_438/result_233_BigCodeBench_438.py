def task_func(numbers, file_path="save.pkl"):
    import pickle
    import os
    import matplotlib.pyplot as plt

    # Validate input
    if not isinstance(numbers, list) or not all(isinstance(n, (int, float)) for n in numbers):
        raise TypeError("Input must be a list of numbers.")

    # Create a matplotlib figure
    fig, ax = plt.subplots()
    ax.plot(numbers)
    plt.close(fig)  # Close the figure to prevent it from displaying

    # Save the figure to a pickle file
    with open(file_path, 'wb') as f:
        pickle.dump(fig, f)

    # Load the figure back from the pickle file
    with open(file_path, 'rb') as f:
        loaded_fig = pickle.load(f)

    # Delete the pickle file
    os.remove(file_path)

    return loaded_fig