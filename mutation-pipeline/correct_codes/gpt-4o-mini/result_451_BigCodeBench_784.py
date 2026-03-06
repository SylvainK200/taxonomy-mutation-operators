import pandas as pd
import random
import csv

def task_func(n, 
           categories=['Sports', 'Technology', 'Business', 'Politics', 'Entertainment'],
           news_sites=['New York Times', 'USA Today', 'Apple News', 'CNN', 'BBC'],
           likert_scale=['Strongly Disagree', 'Disagree', 'Neither Agree nor Disagree', 'Agree', 'Strongly Agree'],
           file_path='news_survey_data.csv',
           random_seed=None):
    """
    Generate a DataFrame with random survey data based on given categories, 
    news sites, and Likert scale responses. The function writes the generated
    data to a CSV file and then reads it into a Pandas DataFrame.
    
    Parameters:
    n (int): The number of survey responses to generate.
    categories (list, optional): Categories of news to choose from. Defaults to ['Sports', 'Technology', 'Business', 'Politics', 'Entertainment'].
    news_sites (list, optional): News sites to choose from. Defaults to ['New York Times', 'USA Today', 'Apple News', 'CNN', 'BBC'].
    likert_scale (list, optional): Likert scale responses to choose from. Defaults to ['Strongly Disagree', 'Disagree', 'Neither Agree nor Disagree', 'Agree', 'Strongly Agree'].
    file_path (str, optional): Path to save the generated CSV file. Defaults to 'news_survey_data.csv'.
    random_seed (int): Seed for rng. Used for generating datapoints. Defaults to None.

    Returns:
    DataFrame: A pandas DataFrame with columns ['Site', 'Category', 'Response', 'Value']. 
               The 'Value' column assigns a numerical value to the Likert scale response (starting from 1).
    """
    
    # Set the random seed for reproducibility
    if random_seed is not None:
        random.seed(random_seed)
    
    # Create a list to store the survey data
    data = []
    
    # Generate random survey responses
    for _ in range(n):
        site = random.choice(news_sites)
        category = random.choice(categories)
        response = random.choice(likert_scale)
        value = likert_scale.index(response) + 1  # Assign numerical value starting from 1
        data.append([site, category, response, value])
    
    # Write the data to a CSV file
    with open(file_path, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Site', 'Category', 'Response', 'Value'])
        writer.writerows(data)
    
    # Read the data back into a Pandas DataFrame
    df = pd.read_csv(file_path)
    
    return df

# Example usage
df = task_func(5, random_seed=1)
print(df)