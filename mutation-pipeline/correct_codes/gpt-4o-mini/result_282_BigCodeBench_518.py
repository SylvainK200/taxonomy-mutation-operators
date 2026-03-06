def task_func(array):
    import pandas as pd
    from scipy.spatial.distance import pdist, squareform

    # Check if the input is a list of lists containing only numbers
    if not all(isinstance(row, list) for row in array) or not all(all(isinstance(x, (int, float)) for x in row) for row in array):
        raise TypeError("Input must be a list of lists containing only integers or floats.")

    # Create DataFrame with alphabetic column names
    num_columns = len(array[0])
    column_names = [chr(65 + i) for i in range(num_columns)]  # 65 is the ASCII for 'A'
    df = pd.DataFrame(array, columns=column_names)

    # Compute the distance matrix
    distances = pdist(df.values, metric='euclidean')
    distance_matrix = pd.DataFrame(squareform(distances))

    return df, distance_matrix

# Example usage:
df, distance_matrix = task_func([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])
print(df)
print(distance_matrix)