import pandas as pd
import matplotlib.pyplot as plt

def task_func(car_dict):
    # Step 1: Create a DataFrame from the dictionary
    df = pd.DataFrame(list(car_dict.items()), columns=['Car', 'Color'])
    
    # Step 2: Count the occurrences of each color
    color_counts = df['Color'].value_counts()
    
    # Step 3: Plot the distribution of colors
    ax = color_counts.plot(kind='bar', color='skyblue', edgecolor='black')
    ax.set_title('Distribution of Vehicle Colors')
    ax.set_xlabel('Color')
    ax.set_ylabel('Frequency')
    
    # Display the plot
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    
    return df, ax

# Example usage:
car_dict = {'Ford': 'Red', 'Toyota': 'Blue', 'Mercedes': 'Black', 'Tesla': 'White', 'BMW': 'Silver'}
df, ax = task_func(car_dict)
print(df)