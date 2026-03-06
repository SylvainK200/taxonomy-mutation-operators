from PIL import Image
import numpy as np
from skimage.transform import resize
import matplotlib.pyplot as plt
import os

def task_func(img_path, scale_factors=[0.5, 0.75, 1.5, 2.0]):
    if not os.path.exists(img_path):
        raise FileNotFoundError(f"The image file {img_path} cannot be found.")
    
    # Open the image and convert it to a numpy array
    original_image = Image.open(img_path)
    original_array = np.array(original_image)
    
    results = []
    
    # Create a figure for displaying images
    fig, axes = plt.subplots(1, len(scale_factors), figsize=(15, 5))
    
    for ax, scale in zip(axes, scale_factors):
        # Calculate new dimensions
        new_shape = (int(original_array.shape[0] * scale), int(original_array.shape[1] * scale))
        
        # Resize the image
        scaled_image = resize(original_array, new_shape, anti_aliasing=True)
        
        # Display the image
        ax.imshow(scaled_image)
        ax.set_title(f"Scale factor: {scale}")
        ax.axis('off')
        
        # Append the result
        results.append((ax, scaled_image))
    
    plt.tight_layout()
    plt.show()
    
    return results

# Example usage
# dummy_img_path = "sample.png"
# Image.fromarray(np.random.randint(0, 255, (20, 20, 3), dtype=np.uint8)).save(dummy_img_path)
# result = task_func('sample.png')
# os.remove(dummy_img_path)
# for ax, img in result:
#     print(ax.get_title(), img.shape)