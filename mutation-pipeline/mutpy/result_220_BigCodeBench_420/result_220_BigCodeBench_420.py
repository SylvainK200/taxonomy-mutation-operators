def task_func(data):
    import pandas as pd
    from sklearn.preprocessing import StandardScaler

    # Convert the input dictionary to a DataFrame
    df = pd.DataFrame(data)

    # Initialize the StandardScaler
    scaler = StandardScaler()

    # Iterate over the columns to identify numeric columns
    for column in df.columns:
        # Try to convert the column to float
        try:
            df[column] = df[column].astype(float)
            # If successful, scale the column
            df[column] = scaler.fit_transform(df[[column]])
        except ValueError:
            # If conversion fails, leave the column unchanged
            pass

    return df