import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter

def task_func(image, sigma=2):
    """
    Apply a Gaussian filter to a given image and draw the original and filtered images side by side.

    Parameters:
    - image (numpy.ndarray): The input image to apply the filter on.
    - sigma (float, optional): The sigma value for the Gaussian filter. Default is 2.

    Returns:
    - ax (numpy.ndarray): Array of Axes objects containing the plot. Two plots with titles 'Original' and 'Filtered'. 
    - filtered_image (numpy.ndarray): The numpy array of pixel values for the filtered image.

    Raises:
    - ValueError: If sigma is non-positive.
    - TypeError: If the input is not a numpy array.
    """
    # Check if the input is a numpy array
    if not isinstance(image, np.ndarray):
        raise TypeError("The input image must be a numpy array.")
    
    # Check if sigma is positive
    if sigma <= 0:
        raise ValueError("Sigma must be a positive number.")

    # Apply Gaussian filter
    filtered_image = gaussian_filter(image, sigma=sigma)

    # Plot the original and filtered images
    fig, ax = plt.subplots(1, 2, figsize=(10, 5))
    ax[0].imshow(image, cmap='gray')
    ax[0].set_title('Original')
    ax[0].axis('off')

    ax[1].imshow(filtered_image, cmap='gray')
    ax[1].set_title('Filtered')
    ax[1].axis('off')

    plt.tight_layout()
    plt.show()

    return ax, filtered_image

# Example usage:
# from skimage import data
# ax, filtered_image = task_func(data.coins())