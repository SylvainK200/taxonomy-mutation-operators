import math
from random import randint, uniform
import numpy as np
import matplotlib.pyplot as plt

def task_func():
    # Generate random frequency, amplitude, and phase shift
    frequency = uniform(0.5, 2.0)  # Random frequency between 0.5 and 2.0 Hz
    amplitude = uniform(0.5, 2.0)  # Random amplitude between 0.5 and 2.0
    phase_shift = uniform(0, 2 * math.pi)  # Random phase shift between 0 and 2π

    # Create a time array from 0 to 2π with 1000 points
    time = np.linspace(0, 2 * math.pi, 1000)

    # Calculate the sine wave
    sine_wave = amplitude * np.sin(frequency * time + phase_shift)

    # Plot the sine wave
    fig, ax = plt.subplots()
    ax.plot(time, sine_wave)

    # Set the title and labels
    ax.set_title('Random Sine Wave')
    ax.set_xlabel('Time')
    ax.set_ylabel('Amplitude')

    # Show the plot
    plt.show()

    # Return the axis object
    return ax

# Example usage
ax = task_func()