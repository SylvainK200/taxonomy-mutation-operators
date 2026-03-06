import pandas as pd
import logging

# Set up basic configuration for logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def task_func(sheet_name, excel_file_location="test.xlsx", csv_file_location="test.csv"):
    """
    Reads data from an Excel spreadsheet, converts it to a CSV file, then calculates the sum of each column in the CSV file.

    Parameters:
    - sheet_name (str): The name of the sheet to load data from.
    - excel_file_location (str): The path to the Excel file. Default is 'test.xlsx'.
    - csv_file_location (str): The path where the CSV file will be saved. Default is 'test.csv'.

    Returns:
    - dict: A dictionary with the sum of each column.

    Raises:
    - FileNotFoundError: If the Excel file does not exist at the specified path.
    - ValueError: If the specified sheet name is not found in the Excel file.
    """
    try:
        # Read the Excel file
        logging.info(f"Reading Excel file from {excel_file_location}, sheet: {sheet_name}")
        df = pd.read_excel(excel_file_location, sheet_name=sheet_name)
        
        # Save the DataFrame to a CSV file
        logging.info(f"Saving data to CSV file at {csv_file_location}")
        df.to_csv(csv_file_location, index=False)
        
        # Calculate the sum of each column
        logging.info("Calculating the sum of each column")
        column_sums = df.sum(numeric_only=True).to_dict()
        
        logging.info(f"Column sums: {column_sums}")
        return column_sums
    
    except FileNotFoundError as e:
        logging.error(f"File not found: {e}")
        raise
    except ValueError as e:
        logging.error(f"Value error: {e}")
        raise

# Example usage
if __name__ == "__main__":
    # Example usage with dummy data
    test_excel_file = 'dummy_test.xlsx'
    test_csv_file = 'dummy_test.csv'
    test_sheet_name = 'TestSheet'
    
    # Create a dummy DataFrame and save it as an Excel file
    data = {'A': [10, 20, 30], 'B': [40, 50, 60]}
    df = pd.DataFrame(data)
    df.to_excel(test_excel_file, sheet_name=test_sheet_name, index=False)
    
    # Call the function
    result = task_func(sheet_name=test_sheet_name, excel_file_location=test_excel_file, csv_file_location=test_csv_file)
    print(result)  # Output should be {'A': 60, 'B': 150}