import random
def task_func(product_list, categories, min_value=10, max_value=100):
    # Initialize lists to store the data for each product
    data = {
        'Product': [],
        'Category': [],
        'Quantity Sold': [],
        'Revenue': [],
        'Total Revenue': []
    }
    
    # Iterate over each product in the product list
    for product in product_list:
        # Randomly select a category for the product
        category = random.choice(categories)
        
        # Randomly determine the quantity sold and revenue per unit
        quantity_sold = random.randint(min_value, max_value)
        revenue = random.randint(min_value, max_value)
        
        # Calculate the total revenue
        total_revenue = quantity_sold * revenue
        
        # Append the data to the lists
        data['Product'].append(product)
        data['Category'].append(category)
        data['Quantity Sold'].append(quantity_sold)
        data['Revenue'].append(revenue)
        data['Total Revenue'].append(total_revenue)
    
    # Create a DataFrame from the data
    df = pd.DataFrame(data)
    
    return df

# Example usage
if __name__ == "__main__":
    random.seed(0)
    report = task_func(['Product 1'], ['Electronics', 'Fashion', 'Home', 'Beauty', 'Sports'], 100, 100)
    print(report)