import pandas as pd
from random import randint

def task_func(name: str, age: int, code: str, salary: float, bio: str) -> pd.DataFrame:
    # Predefined names and job titles
    valid_names = ['John', 'Alice', 'Bob', 'Charlie', 'David']
    job_titles = ['Engineer', 'Manager', 'Analyst', 'Developer', 'Tester']
    
    # Check if the provided name is valid
    if name not in valid_names:
        raise ValueError(f"Name must be one of {valid_names}")
    
    # Randomly select a job title
    job_title = job_titles[randint(0, len(job_titles) - 1)]
    
    # Create a DataFrame with the provided details
    data = {
        'Name': [name],
        'Age': [age],
        'Code': [code],
        'Salary': [salary],
        'Bio': [bio],
        'Job Title': [job_title]
    }
    
    data_df = pd.DataFrame(data)
    return data_df

# Example usage:
# random.seed(0)
# df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
# print(df)