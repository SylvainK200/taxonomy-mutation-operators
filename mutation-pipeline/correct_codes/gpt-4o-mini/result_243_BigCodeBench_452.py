import numpy as np
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

def task_func(n_samples=100, n_features=10, random_seed=None):
    # Generate synthetic regression data
    X, y = make_regression(n_samples=n_samples, n_features=n_features, noise=0.1, random_state=random_seed)
    
    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=random_seed)
    
    # Create and fit the linear regression model
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Make predictions on the test set
    predictions = model.predict(X_test)
    
    # Calculate the mean squared error
    mse = mean_squared_error(y_test, predictions)
    
    # Get the coefficients and intercept of the model
    coefficients = model.coef_
    intercept = model.intercept_
    
    return predictions, coefficients, intercept, mse

# Example usage
predictions, coefficients, intercept, mse = task_func(100, 5, random_seed=42)
print("Predictions:", predictions[:3])
print("Coefficients:", coefficients)
print("Intercept:", intercept)
print("Mean Squared Error:", mse)