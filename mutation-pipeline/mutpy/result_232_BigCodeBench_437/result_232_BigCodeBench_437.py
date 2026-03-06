import pickle
import os
import pandas as pd

def task_func(df, file_name="save.pkl"):
    """
    Save the provided Pandas DataFrame "df" in a pickle file with the given name, read it
    back for validation, and delete the intermediate file.

    Parameters:
    df (DataFrame): The pandas DataFrame to be saved.
    file_name (str, optional): Name of the file where the DataFrame will be saved. Defaults to 'save.pkl'.

    Returns:
    loaded_df (pd.DataFrame): The loaded DataFrame from the specified file.
    """
    # Save the DataFrame to a pickle file
    with open(file_name, 'wb') as file:
        pickle.dump(df, file)

    # Load the DataFrame back from the pickle file
    with open(file_name, 'rb') as file:
        loaded_df = pickle.load(file)

    # Delete the pickle file
    os.remove(file_name)

    return loaded_df