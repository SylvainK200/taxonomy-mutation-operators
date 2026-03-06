import pandas as pd
from random import choices, seed

def task_func(products, ratings, weights, random_seed=42):
    # Set the random seed for reproducibility
    seed(random_seed)
    
    # Generate random ratings for each product based on the given weights
    random_ratings = choices(ratings, weights, k=len(products))
    
    # Create a DataFrame with the products and their corresponding ratings
    df = pd.DataFrame({'Product': products, 'Rating': random_ratings})
    
    # Sort the DataFrame by 'Rating' in descending order
    df_sorted = df.sort_values(by='Rating', ascending=False).reset_index(drop=True)
    
    return df_sorted

# Example usage
products = ["iPhone", "iPad", "Macbook", "Airpods", "Apple Watch"]
ratings = [1, 2, 3, 4, 5]
weights = [0.05, 0.1, 0.2, 0.3, 0.35]
df = task_func(products, ratings, weights, 42)
print(df)