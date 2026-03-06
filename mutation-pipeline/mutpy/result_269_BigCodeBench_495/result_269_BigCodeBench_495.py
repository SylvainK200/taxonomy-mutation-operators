def task_func(days, random_seed=0):
    import pandas as pd
    import numpy as np

    # Set the random seed for reproducibility
    np.random.seed(random_seed)

    # Define the start date
    start_date = '2023-01-01'

    # Generate a date range for the specified number of days
    dates = pd.date_range(start=start_date, periods=days, freq='D')

    # Define the columns for the DataFrame
    columns = ['Groceries', 'Entertainment', 'Rent', 'Utilities', 'Miscellaneous']

    # Generate random data for each column
    data = np.random.randint(0, 101, size=(days, len(columns)))

    # Create the DataFrame with the generated data
    df = pd.DataFrame(data, index=dates, columns=columns)

    return df