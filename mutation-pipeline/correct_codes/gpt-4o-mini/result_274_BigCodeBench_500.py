import xlwt
import os
from collections import OrderedDict

# Constants
FIELDS = ['ID', 'Name', 'Age']

def task_func(values, filename):
    """
    Writes a list of OrderedDicts to an Excel file. Each OrderedDict in the list represents a row in the Excel sheet,
    and each key in the OrderedDict corresponds to a column defined in the FIELDS constant comprising column names 
    'ID', 'Name', and 'Age'.

    Parameters:
    values (list of OrderedDict): A list where each element is an OrderedDict with keys matching the FIELDS constant.
    filename (str): The filename for the Excel file to be created. It should include the '.xls' extension.

    Returns:
    str: The absolute path of the created Excel file.
    """
    # Create a new workbook and add a worksheet
    workbook = xlwt.Workbook()
    worksheet = workbook.add_sheet('Sheet1')

    # Write the header row
    for col, field in enumerate(FIELDS):
        worksheet.write(0, col, field)

    # Write the data rows
    for row, data in enumerate(values, start=1):
        for col, field in enumerate(FIELDS):
            worksheet.write(row, col, data.get(field, ''))

    # Save the workbook
    workbook.save(filename)

    # Return the absolute path of the created file
    return os.path.abspath(filename)

# Example usage
if __name__ == "__main__":
    from collections import OrderedDict

    data = [
        OrderedDict([('ID', 1), ('Name', 'John Doe'), ('Age', 30)]),
        OrderedDict([('ID', 2), ('Name', 'Jane Doe'), ('Age', 28)])
    ]
    path = task_func(data, 'test_data.xls')
    print(f"Excel file created at: {path}")

    empty_data = []
    path = task_func(empty_data, 'empty_data.xls')
    print(f"Excel file created at: {path}")