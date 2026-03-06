import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def task_func(data='/path/to/data.csv', emp_prefix='EMP'):
    """
    Load a CSV file into a DataFrame, filter the lines in which the employee ID begins with a prefix, and draw a histogram of its age.

    Parameters:
    - data (str): The path to the data file. Default is '/path/to/data.csv'.
    - emp_prefix (str): The prefix of the employee IDs. Default is 'EMP'.

    Returns:
    - DataFrame: A pandas DataFrame with the filtered data, containing the columns 'Employee ID' and 'Age'.
    - Axes: A histogram plot of the 'Age' column of the filtered data.
    """
    # Load the CSV file into a DataFrame
    df = pd.read_csv(data)
    
    # Filter the DataFrame for rows where 'Employee ID' starts with the given prefix
    filtered_df = df[df['Employee ID'].str.startswith(emp_prefix)]
    
    # Plot a histogram of the 'Age' column
    plt.figure(figsize=(10, 6))
    ax = sns.histplot(filtered_df['Age'], bins=10, kde=True)
    plt.title('Age Distribution of Employees with ID Prefix "{}"'.format(emp_prefix))
    plt.xlabel('Age')
    plt.ylabel('Frequency')
    
    # Show the plot
    plt.show()
    
    # Return the filtered DataFrame and the Axes object
    return filtered_df, ax

# Example usage:
# df, ax = task_func('/path/to/your/data.csv', 'EMP')
# print(df)