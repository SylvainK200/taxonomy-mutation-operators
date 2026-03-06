from PIL import Image
import matplotlib.pyplot as plt
import numpy as np
import os

def task_func(img_path, angle):
    """
    Open an image, rotate it around a certain angle, and then display both the original and the rotated images side by side. 
    Additionally, return both images as numpy arrays.

    Parameters:
    img_path (str): The path of the image file.
    angle (float): The angle to rotate the image (in degrees).

    Returns:
    tuple: A tuple containing two numpy arrays, the first representing the original image and 
           the second representing the rotated image. Expands the rotated image to make it large enough to hold the entire rotated image.

    Raises:
    FileNotFoundError: If the image file does not exist at the specified path.
    """
    # Check if the file exists
    if not os.path.exists(img_path):
        raise FileNotFoundError(f"The image file does not exist at the specified path: {img_path}")

    # Open the image
    original_img = Image.open(img_path)

    # Rotate the image
    rotated_img = original_img.rotate(angle, expand=True)

    # Convert images to numpy arrays
    original_img_array = np.array(original_img)
    rotated_img_array = np.array(rotated_img)

    # Display the images side by side
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    axes[0].imshow(original_img)
    axes[0].set_title('Original Image')
    axes[0].axis('off')

    axes[1].imshow(rotated_img)
    axes[1].set_title(f'Rotated Image by {angle} degrees')
    axes[1].axis('off')

    plt.tight_layout()
    plt.show()

    return original_img_array, rotated_img_array

# Example usage:
# img_path = 'sample.png'
# original_img_array, rotated_img_array = task_func(img_path, 45)