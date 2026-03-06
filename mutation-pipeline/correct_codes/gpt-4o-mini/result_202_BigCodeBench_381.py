def task_func(file_path='arena.csv', target_column='Index', seed=42):
    import pandas as pd
    from sklearn.ensemble import RandomForestClassifier
    import seaborn as sns
    import matplotlib.pyplot as plt
    import os

    # Check if the file exists
    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"The file {file_path} does not exist.")

    # Load the data
    data = pd.read_csv(file_path)

    # Check if the target column exists
    if target_column not in data.columns:
        raise ValueError(f"The target column '{target_column}' is not in the data.")

    # Drop rows with any NaN values
    data = data.dropna()

    # Separate features and target
    X = data.drop(columns=[target_column])
    y = data[target_column]

    # Initialize and train the RandomForestClassifier
    model = RandomForestClassifier(random_state=seed)
    model.fit(X, y)

    # Get feature importances
    importances = model.feature_importances_

    # Plot feature importances
    feature_names = X.columns
    importance_df = pd.DataFrame({'Feature': feature_names, 'Importance': importances})
    importance_df = importance_df.sort_values(by='Importance', ascending=False)

    plt.figure(figsize=(10, 6))
    ax = sns.barplot(x='Importance', y='Feature', data=importance_df)
    plt.title('Feature Importances')
    plt.xlabel('Importance')
    plt.ylabel('Feature')
    plt.tight_layout()

    # Show the plot
    plt.show()

    return ax, importances

# Example usage:
# file_path = 'arena.csv'
# ax, importances = task_func(file_path, 'Index')