import pandas as pd
import codecs

def task_func(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Decodes all Unicode escape strings in a particular column ("UnicodeString") in a given Pandas DataFrame.

    Parameters:
    dataframe (pd.DataFrame): The pandas DataFrame which must contain the column "UnicodeString".

    Returns:
    pd.DataFrame: The DataFrame with decoded strings in the "UnicodeString" column.

    Raises:
    KeyError: If the column "UnicodeString" does not exist in the DataFrame.
    TypeError: If the input is not a Pandas DataFrame.
    """
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("The input must be a Pandas DataFrame.")
    
    if "UnicodeString" not in dataframe.columns:
        raise KeyError("The DataFrame must contain a column named 'UnicodeString'.")
    
    # Decode the Unicode escape sequences in the "UnicodeString" column
    dataframe["UnicodeString"] = dataframe["UnicodeString"].apply(lambda x: codecs.decode(x, 'unicode_escape'))
    
    return dataframe

# Example usage:
if __name__ == "__main__":
    df = pd.DataFrame({
        'Name': ['John', 'Anna', 'Peter'],
        'Age': [27, 23, 29],
        'Salary': [50000, 60000, 70000],
        'UnicodeString': ['\\u004A\\u006F\\u0068\\u006E', '\\u0041\\u006E\\u006E\\u0061', '\\u0050\\u0065\\u0074\\u0065\\u0072']
    })
    print(task_func(df))