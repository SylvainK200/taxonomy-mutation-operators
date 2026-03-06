import pandas as pd
import random
import matplotlib.pyplot as plt

def task_func(num_rows=100, categories=["a", "b", "c", "d", "e"], random_seed=42):
    # Validate the input
    if num_rows < 1:
        raise ValueError("num_rows must be at least 1.")
    
    # Set the random seed for reproducibility
    random.seed(random_seed)
    
    # Generate random categories and values
    data = {
        "Category": [random.choice(categories) for _ in range(num_rows)],
        "Value": [random.randint(1, 100) for _ in range(num_rows)]
    }
    
    # Create a DataFrame
    df = pd.DataFrame(data)
    
    # Generate a bar chart of category counts
    category_counts = df['Category'].value_counts()
    ax = category_counts.plot(kind='bar', title='Category Counts')
    plt.xlabel('Category')
    plt.ylabel('Count')
    
    # Return the DataFrame and the Axes object
    return df, ax

# Example usage
if __name__ == "__main__":
    df, ax = task_func(num_rows=5)
    print(df)
    plt.show()