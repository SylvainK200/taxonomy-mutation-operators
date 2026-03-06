import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def task_func(list_of_pairs):
    """
    Create a Pandas DataFrame from a list of pairs and visualize the data using a bar chart.
    - The title of the barplot should be set to 'Category vs Value'`.

    Parameters:
    list_of_pairs (list of tuple): Each tuple contains:
        - str: Category name.
        - int: Associated value.

    Returns:
    tuple:
        - DataFrame: A pandas DataFrame with columns 'Category' and 'Value'.
        - Axes: A matplotlib Axes displaying a bar chart of categories vs. values.

    Requirements:
    - pandas
    - matplotlib.pyplot
    - seaborn

    Example:
    >>> list_of_pairs = [('Fruits', 5), ('Vegetables', 9)]
    >>> df, ax = task_func(list_of_pairs)
    >>> print(df)
         Category  Value
    0      Fruits      5
    1  Vegetables      9
    """
    # TODO: Implement the task_func function
    df = pd.DataFrame(list_of_pairs, columns=['Category', 'Value'])
    ax = sns.barplot(x='Category', y='Value', data=df)
    ax.set_title('Category vs Value')
    return df, ax


def main():
    """
    Create a Pandas DataFrame from a list of pairs and visualize the data using a bar chart.
    - The title of the barplot should be set to 'Category vs Value'`.

    Parameters:
    list_of_pairs (list of tuple): Each tuple contains:
        - str: Category name.
        - int: Associated value.

    Returns:
    tuple:
        - DataFrame: A pandas DataFrame with columns 'Category' and 'Value'.
        - Axes: A matplotlib Axes displaying a bar chart of categories vs. values.

    Requirements:
    - pandas
    - matplotlib.pyplot
    - seaborn

    Example:
    >>> list_of_pairs = [('Fruits', 5), ('Vegetables', 9)]
    >>> df, ax = task_func(list_of_pairs)
    >>> print(df)
         Category  Value
    0      Fruits      5
    1  Vegetables      9
    """
    # TODO: Implement the main function
    list_of_pairs = [('Fruits', 5), ('Vegetables', 9)]
    df, ax = task_func(list_of_pairs)
    print(df)


if __name__ == '__main__':
    main()


# %%
# ## Tests
#
# Tests are written using the `pytest` framework.
#
# The following tests are already implemented for you, but they are not sufficient.
# You need to implement the `task_func` function in such a way that the tests pass.
#
# Run the following command to execute the tests:
#
# ```
# python -m pytest -v test_task_func.py
# ```
#
# Additional tests may be added as required.
#
# ## Solution
#
# The following solution is already implemented for you.

# %%
# %load test_task_func.py

# %%
# %load task_func.py

# %%
# %load main.py

# %% [markdown]
# ## Submission checklist
# 1. Created function called `task_func` with correct inputs and outputs.
# 1. Function has been tested with sample data.
# 1. All other cells have been executed (those with a `