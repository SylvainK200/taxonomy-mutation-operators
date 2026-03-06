def task_func(N=100, CATEGORIES=["A", "B", "C", "D", "E"], seed=42):
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt

    # Set the random seed for reproducibility
    np.random.seed(seed)

    # Generate random values for 'x' and 'y'
    x = np.random.rand(N)
    y = np.random.rand(N)

    # Ensure each category appears at least once if N >= len(CATEGORIES)
    if N >= len(CATEGORIES):
        # Start with one of each category
        categories = np.random.choice(CATEGORIES, N - len(CATEGORIES))
        categories = np.concatenate([categories, CATEGORIES])
        np.random.shuffle(categories)
    else:
        # Randomly sample categories without replacement
        categories = np.random.choice(CATEGORIES, N, replace=False)

    # Create the DataFrame
    df = pd.DataFrame({'x': x, 'y': y, 'category': categories})

    # Create the scatter plot
    fig, ax = plt.subplots()
    for category in CATEGORIES:
        subset = df[df['category'] == category]
        ax.scatter(subset['x'], subset['y'], label=category)

    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.legend(title='Category')
    plt.title('Scatter plot of x vs y colored by category')

    # Show the plot
    plt.show()

    return df, ax

# Example usage
df, ax = task_func()
print(df.head())