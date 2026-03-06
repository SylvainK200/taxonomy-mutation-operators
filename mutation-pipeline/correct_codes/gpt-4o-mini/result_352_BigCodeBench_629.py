import os
import pandas as pd

OUTPUT_DIR = './output'

def task_func(dataset, filename, output_dir=OUTPUT_DIR):
    """
    Writes multiple Pandas DataFrames to a single CSV file, separating each DataFrame by a line of hyphens ("------").

    Parameters:
    - dataset (list of pd.DataFrame): A list containing the DataFrames to be written to the file.
    - filename (str): The name of the file (excluding the path) where the DataFrames will be written.
    - output_dir (str, optional): the output directory.

    Returns:
    None: The function writes the DataFrames to a CSV file but does not return any value.
    """
    # Ensure the output directory exists
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Construct the full file path
    file_path = os.path.join(output_dir, filename)

    # Open the file in write mode
    with open(file_path, 'w') as f:
        for i, df in enumerate(dataset):
            # Write the DataFrame to the file
            df.to_csv(f, index=False)
            
            # If it's not the last DataFrame, write a separator
            if i < len(dataset) - 1:
                f.write('------\n')

# Example usage
if __name__ == "__main__":
    import pandas as pd
    df1 = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
    df2 = pd.DataFrame({"D": [5, 6], "E": [7, 8]})
    task_func([df1, df2], 'sample.csv')