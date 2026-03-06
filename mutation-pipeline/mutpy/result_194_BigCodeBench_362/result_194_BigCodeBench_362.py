import pandas as pd
import os

def task_func(original_file_location="test.xlsx", new_file_location="new_test.xlsx", sheet_name="Sheet1"):
    # Check if the original file exists
    if not os.path.exists(original_file_location):
        raise FileNotFoundError(f"The file {original_file_location} does not exist.")
    
    # Load the data from the specified sheet in the original Excel file
    try:
        df = pd.read_excel(original_file_location, sheet_name=sheet_name)
    except ValueError as e:
        raise ValueError(f"The sheet {sheet_name} does not exist in the workbook.") from e
    
    # Save the DataFrame to a new Excel file
    df.to_excel(new_file_location, index=False, sheet_name=sheet_name)
    
    # Read the new Excel file back into a DataFrame
    new_df = pd.read_excel(new_file_location, sheet_name=sheet_name)
    
    # Return the DataFrame
    return new_df

# Example usage
# file_path, file_new_path, sheet_name = 'test.xlsx', 'new_test.xlsx', 'Sheet1'
# create_dummy_excel(file_path, sheet_name)
# df = task_func(file_path, file_new_path, sheet_name)
# os.remove(file_path)
# os.remove(file_new_path)