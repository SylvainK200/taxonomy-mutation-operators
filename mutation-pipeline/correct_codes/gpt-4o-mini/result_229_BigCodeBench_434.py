import pandas as pd
import re
import random

def task_func(s: str, seed: int = 0) -> pd.DataFrame:
    # Set the random seed for reproducibility
    random.seed(seed)
    
    # Define the list of possible product names
    product_names = ['Apple', 'Banana', 'Orange', 'Pear', 'Grape']
    
    # Split the input string into lines
    lines = s.strip().split('\n')
    
    # Initialize lists to store the parsed data
    ids = []
    quantities = []
    codes = []
    prices = []
    descriptions = []
    
    # Iterate over each line to parse the data
    for line in lines:
        # Use regex to split the line into parts
        parts = re.split(r'\s+', line.strip(), maxsplit=4)
        
        # Check if the line has exactly 5 parts
        if len(parts) != 5:
            raise ValueError("Each line must have exactly 5 parts: ID, Quantity, Code, Price, Description")
        
        # Append the parsed data to respective lists
        ids.append(parts[0])
        quantities.append(int(parts[1]))
        codes.append(parts[2])
        prices.append(int(parts[3]))
        descriptions.append(parts[4])
    
    # Create a mapping from code to product name
    unique_codes = list(set(codes))
    code_to_product = {code: random.choice(product_names) for code in unique_codes}
    
    # Map each code to a product name
    products = [code_to_product[code] for code in codes]
    
    # Create a DataFrame from the parsed data
    data_df = pd.DataFrame({
        'ID': ids,
        'Quantity': quantities,
        'Code': codes,
        'Price': prices,
        'Product': products,
        'Description': descriptions
    })
    
    return data_df

# Example usage:
s = '1 10 A10B 100 This is a description with spaces\n2 20 B20C 200 Another description example'
df = task_func(s)
print(df)