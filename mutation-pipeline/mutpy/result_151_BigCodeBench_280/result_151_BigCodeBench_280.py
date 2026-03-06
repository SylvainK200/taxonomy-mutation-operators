import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft

def task_func(signal, precision=2, seed=777):
    """
    Calculate the one-dimensional discrete N-point Fourier Transform (DFT) for a real or complex sequence (signal) 
    using the Fast Fourier Transform (FFT) algorithm. Plot the original signal and the transformed signal, rounding 
    the transformed signal values to the specified accuracy. The title of the plots will be 'Original Signal' and 'Transformed Signal'.

    Parameters:
    - signal (array): An array representing the signal.
    - precision (int, optional): The number of decimal places to which to round the transformed signal values. 
                                 Defaults to 2.
    - seed (int, optional): The seed for the random number generator. Defaults to 777.

    Returns:
    - ndarray: A numpy array of transformed signal values (rounded to the specified precision).
    - tuple: A tuple containing the Axes objects for the original signal and transformed signal plots.
    """
    # Set the random seed
    np.random.seed(seed)
    
    # Compute the FFT of the signal
    transformed_signal = fft(signal)
    
    # Round the transformed signal to the specified precision
    transformed_signal_rounded = np.round(transformed_signal, decimals=precision)
    
    # Plot the original signal
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6))
    ax1.plot(signal, marker='o')
    ax1.set_title('Original Signal')
    ax1.set_xlabel('Sample')
    ax1.set_ylabel('Amplitude')
    
    # Plot the transformed signal
    ax2.plot(transformed_signal_rounded.real, marker='o', label='Real Part')
    ax2.plot(transformed_signal_rounded.imag, marker='x', label='Imaginary Part')
    ax2.set_title('Transformed Signal')
    ax2.set_xlabel('Frequency Bin')
    ax2.set_ylabel('Amplitude')
    ax2.legend()
    
    # Adjust layout
    plt.tight_layout()
    plt.show()
    
    return transformed_signal_rounded, (ax1, ax2)

# Example usage
signal = np.array([0., 1., 0., -1.])
transformed_signal, (ax1, ax2) = task_func(signal)
print(transformed_signal)