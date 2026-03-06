def task_func(df, target_column, target_values=None):
    # Validate input parameters
    if not isinstance(df, pd.DataFrame):
        raise ValueError("df must be a pandas DataFrame")
    if not isinstance(target_column, str):
        raise ValueError("target_column must be a string")
    if target_values is not None and not isinstance(target_values, (list, np.ndarray)):
        raise ValueError("target_values must be an array-like object")

    # Replace elements not in target_values with zeros
    if target_values is not None:
        df = df.applymap(lambda x: x if x in target_values else 0)

    # Separate features and target
    X = df.drop(columns=[target_column])
    y = df[target_column]

    # Initialize and fit the Linear Regression model
    model = LinearRegression()
    model.fit(X, y)

    return model

# Example usage
if __name__ == "__main__":
    rng = np.random.default_rng(seed=0)
    df = pd.DataFrame(rng.integers(0, 100, size=(1000, 2)), columns=['A', 'predict'])
    model = task_func(df, 'predict')
    print("Coefficients:", model.coef_)
    print("Intercept:", model.intercept_)

    df = pd.DataFrame(rng.integers(0, 100, size=(1000, 5)), columns=['A', 'B', 'C', 'D', 'predict'])
    model = task_func(df, 'predict')
    print("Coefficients:", model.coef_)
    print("Intercept:", model.intercept_)