import os
def task_func(directory):
    # Iterate over all items in the directory
    for item in os.listdir(directory):
        item_path = os.path.join(directory, item)
        
        # Check if the item is a file
        if os.path.isfile(item_path):
            # Extract the file extension
            _, extension = os.path.splitext(item)
            extension = extension.lstrip('.').lower()  # Remove the dot and convert to lowercase
            
            # If the file has an extension
            if extension:
                # Create a new directory for the extension if it doesn't exist
                extension_dir = os.path.join(directory, extension)
                if not os.path.exists(extension_dir):
                    os.makedirs(extension_dir)
                
                # Move the file to the new directory
                shutil.move(item_path, os.path.join(extension_dir, item))

# Example usage:
# import tempfile
# temp_dir = tempfile.mkdtemp()
# with open(temp_dir + '/file1.txt', 'w') as f:
#     _ = f.write('This is a text file.')
# task_func(temp_dir)
# print(os.listdir(temp_dir))  # Output should be ['txt']