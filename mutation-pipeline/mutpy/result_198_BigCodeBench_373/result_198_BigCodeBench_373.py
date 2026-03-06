import numpy as np
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt

def quadratic(x, a, b, c):
    """Quadratic function a*x^2 + b*x + c."""
    return a * x**2 + b * x + c

def task_func(l, x_data, plot=False):
    """
    Adjust a quadratic curve to the specified data and return the parameters and fitted values.
    
    Parameters:
    l (numpy array): The input y-values.
    x_data (numpy array): The x-values corresponding to l.
    plot (bool, optional): If True, a plot will be returned. Default is False.
    
    Returns:
    tuple: A tuple containing the following:
        - params (numpy array): Parameters of the fitted curve.
        - fitted_values (numpy array): Fitted y-values for the provided x_data.
        - ax (matplotlib.axes._axes.Axes, optional): Axes object of the plot if plot=True.
    """
    # Fit the quadratic curve
    params, _ = curve_fit(quadratic, x_data, l)
    
    # Calculate the fitted values
    fitted_values = quadratic(x_data, *params)
    
    if plot:
        fig, ax = plt.subplots()
        ax.plot(x_data, l, 'o', label='Data')
        ax.plot(x_data, fitted_values, '-', label='Fitted curve')
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        ax.legend()
        plt.show()
        return params, fitted_values, ax
    
    return params, fitted_values

# Example usage
if __name__ == "__main__":
    l = np.array([1, 4, 9, 16, 25])
    x_data = np.array([1, 2, 3, 4, 5])
    params, fitted_values = task_func(l, x_data, plot=True)
    print("Parameters:", params)
    print("Fitted values:", fitted_values)