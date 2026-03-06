import pandas as pd
from random import randint


def task_func(name: str, age: int, code: str, salary: float, bio: str) -> pd.DataFrame:
    """
    Generate a Pandas DataFrame of employees with their details based on the input provided.

    Parameters:
    - name (str): Name of the employee. This is case-sensitive. Must be one of the predefined
                  names: 'John', 'Alice', 'Bob', 'Charlie', 'David', otherwise the function raises
                  ValueError.
    - age (int): Age of the employee.
    - code (str): Code of the employee.
    - salary (float): Salary of the employee.
    - bio (str): Biography of the employee.

    Returns:
    data_df (pd.DataFrame): dataframe with columns: 'Name', 'Age', 'Code', 'Salary', 'Bio', 'Job Title'.
               The 'Job Title' is randomly assigned from the predefined job titles:
               'Engineer', 'Manager', 'Analyst', 'Developer', 'Tester'.

    Requirements:
    - pandas
    - random.randint

    Example:
    >>> random.seed(0)
    >>> df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    >>> print(df)
       Name  Age  Code  Salary                        Bio  Job Title
    0  John   30  A10B  5000.0  This is a bio with spaces  Developer
    """
    # TODO: Implement the function
    # raise NotImplementedError
    # return data_df

    # Check if the name is valid
    if name not in ['John', 'Alice', 'Bob', 'Charlie', 'David']:
        raise ValueError("Invalid name")

    # Create a dictionary of employee details
    employee_details = {
        'Name': name,
        'Age': age,
        'Code': code,
        'Salary': salary,
        'Bio': bio
    }

    # Create a list of job titles
    job_titles = ['Engineer', 'Manager', 'Analyst', 'Developer', 'Tester']

    # Create a dictionary of employee details with job title
    employee_details_with_job_title = {
        **employee_details,
        'Job Title': job_titles[randint(0, len(job_titles) - 1)]
    }

    # Create a dataframe from the dictionary
    data_df = pd.DataFrame(employee_details_with_job_title, index=[0])

    return data_df


if __name__ == '__main__':
    # Test the function
    random.seed(0)
    df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    print(df)

    # Test the function
    random.seed(0)
    df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    print(df)

    # Test the function
    random.seed(0)
    df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    print(df)

    # Test the function
    random.seed(0)
    df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    print(df)

    # Test the function
    random.seed(0)
    df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    print(df)

    # Test the function
    random.seed(0)
    df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    print(df)

    # Test the function
    random.seed(0)
    df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    print(df)

    # Test the function
    random.seed(0)
    df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    print(df)

    # Test the function
    random.seed(0)
    df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    print(df)

    # Test the function
    random.seed(0)
    df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    print(df)

    # Test the function
    random.seed(0)
    df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    print(df)

    # Test the function
    random.seed(0)
    df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    print(df)

    # Test the function
    random.seed(0)
    df = task_func("John", 30, "A10B", 5000.0, "This is a bio with spaces")
    print(df)

    # Test the function