import collections
import matplotlib.pyplot as plt

def task_func(data):
    # Step 1: Validate input data
    for entry in data:
        for fruit, quantity in entry.items():
            if quantity < 0:
                raise ValueError(f"Sales quantity for {fruit} cannot be negative.")

    # Step 2: Combine sales quantities
    total_sales = collections.defaultdict(int)
    for entry in data:
        for fruit, quantity in entry.items():
            total_sales[fruit] += quantity

    # Convert defaultdict to a regular dictionary
    total_sales = dict(total_sales)

    # Step 3: Create a bar chart
    if total_sales:
        fruits = list(total_sales.keys())
        quantities = list(total_sales.values())
        colors = ['red', 'yellow', 'green', 'blue', 'purple']
        # Ensure we have enough colors for all fruits
        color_map = {fruit: colors[i % len(colors)] for i, fruit in enumerate(fruits)}
        bar_colors = [color_map[fruit] for fruit in fruits]

        fig, ax = plt.subplots()
        bars = ax.bar(fruits, quantities, color=bar_colors)
        ax.set_xlabel('Fruits')
        ax.set_ylabel('Total Sales')
        ax.set_title('Total Fruit Sales')
        plt.show()
        return total_sales, bars
    else:
        return {}, None

# Example usage
sales, plot = task_func([{'apple': 10, 'banana': 15, 'cherry': 12},
                         {'apple': 12, 'banana': 20, 'cherry': 14},
                         {'apple': 15, 'banana': 18, 'cherry': 15},
                         {'apple': 11, 'banana': 17, 'cherry': 13}])
print(sales)