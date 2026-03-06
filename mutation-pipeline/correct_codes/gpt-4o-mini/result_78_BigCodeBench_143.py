import numpy as np
import matplotlib.pyplot as plt

def task_func():
    # Define the range of x values
    x_values = np.linspace(-10, 10, 400)
    
    # Calculate the corresponding y values for the equation y = 2x + 1
    y_values = 2 * x_values + 1
    
    # Create the plot
    fig, ax = plt.subplots()
    
    # Plot the line y = 2x + 1
    ax.plot(x_values, y_values, 'r-', label='y=2x+1')
    
    # Mark the solution point at x = 2
    x_solution = 2
    y_solution = 2 * x_solution + 1
    ax.plot(x_solution, y_solution, 'go', label='Solution at x=2')
    
    # Set the title and labels
    ax.set_title('Solution of the equation y=2x+1 at x=2')
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    
    # Set the x-axis range
    ax.set_xlim(-10, 10)
    
    # Add a legend
    ax.legend()
    
    # Show the plot
    plt.show()
    
    # Return the Axes object
    return ax

# Example usage
ax = task_func()