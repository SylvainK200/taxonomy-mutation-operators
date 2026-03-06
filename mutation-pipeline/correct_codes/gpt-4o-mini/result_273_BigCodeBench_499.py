import xlwt
import os
import io
import csv

def task_func(csv_content, filename):
    """
    Converts CSV content into an Excel file and saves it with the given filename. The function reads the CSV content,
    creates a new Excel workbook, writes the data into the workbook, and saves it as an Excel file.

    Parameters:
    csv_content (str): The CSV content as a string, where rows are separated by newlines and columns by commas.
    filename (str): The name of the Excel file to be created, including the .xls extension.

    Returns:
    str: The absolute path of the created Excel file.
    """
    # Create a new workbook and add a worksheet
    workbook = xlwt.Workbook()
    worksheet = workbook.add_sheet('Sheet1')

    # Use StringIO to read the CSV content
    csv_file = io.StringIO(csv_content)
    csv_reader = csv.reader(csv_file)

    # Write the CSV data to the Excel worksheet
    for row_index, row in enumerate(csv_reader):
        for col_index, cell in enumerate(row):
            worksheet.write(row_index, col_index, cell)

    # Save the workbook to the specified filename
    workbook.save(filename)

    # Return the absolute path of the created Excel file
    return os.path.abspath(filename)

# Example usage:
# csv_content = 'ID,Name,Age\n1,John Doe,30\n2,Jane Doe,28'
# print(task_func(csv_content, 'test_data.xls'))