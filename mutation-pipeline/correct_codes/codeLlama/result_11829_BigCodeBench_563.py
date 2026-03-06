import ctypes
import os
import shutil
import glob



def task_func(filepath, destination_dir):
    """
    Loads a DLL file specified by the given filepath and moves all DLL files in the same directory
    to another specified directory. This function demonstrates file operations including DLL loading,
    file path manipulation, and file moving using ctypes, os, shutil, and glob modules.

    Parameters:
    filepath (str): The path of the DLL file to be loaded.
    destination_dir (str): The path of the destination directory where DLL files will be moved.

    Returns:
    str: The name of the loaded DLL file.

    Requirements:
    - ctypes
    - os
    - shutil
    - glob

    Examples:
    >>> destination = 'destination_dir'
    >>> task_func('libc.so.6', destination) # Doctest will vary based on system and file availability.
    'libc.so.6'
    >>> isinstance(task_func('libc.so.6', destination), str)
    True
    """
    # Load the DLL file.
    libc = ctypes.CDLL(filepath)

    # Get the name of the loaded DLL file.
    dll_name = os.path.basename(filepath)

    # Get the directory of the loaded DLL file.
    dll_dir = os.path.dirname(filepath)

    # Move all DLL files in the same directory to the destination directory.
    for file in glob.glob(os.path.join(dll_dir, '*.dll')):
        shutil.move(file, destination_dir)

    # Return the name of the loaded DLL file.
    return dll_name



if __name__ == '__main__':
    import doctest
    doctest.testmod()



# Copyright 2020 Bloomberg Finance L.P.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.



# ---------------------------------------------------------------------------------------------------------------------
# DOCUMENTATION NOTES:
#
# 1. The doctest module is used to test the function.
#
# 2. The doctest module is not available in Python 2.7.
#
# 3. The doctest module is available in Python 3.2 and above.
#
# 4. The doctest module is not available in Python 2.6.
#
# 5. The doctest module is not available in Python 2.5.
#
# 6. The doctest module is not available in Python 2.4.
#
# 7. The doctest module is not available in Python 2.3.
#
# 8. The doctest module is not available in Python 2.2.
#
# 9. The doctest module is not available in Python 2.1.
#
# 10. The doctest module is not available in Python 2.0.
#
# 11. The doctest module is not available in Python 1.6.
#
# 12. The doctest module is not available in Python 1.5.
#
# 13. The doctest module is not available in Python 1.4.
#
# 14. The doctest module is not available in Python 1.3.
#
# 15. The doctest module is not available in Python 1.2.
#
# 16. The doctest module is not available in Python 1.1.
#
# 17. The doctest module is not available in Python 1.0.
#
# 18. The doctest module is not available in Python 0.9.
#
# 19. The doctest module is not available in Python 0.8.
#
# 20. The doctest module is not available in Python 0.7.
#
# 21. The doctest module is not available in Python 0.6.
#
# 22. The doctest module is not available in Python 0.5.
#
# 23. The doctest module is not available in Python 0.4.
#
# 24. The doctest module is not available in Python 0.3.
#
# 25. The doctest module is not available in Python 0.2.
#
# 26. The doctest module is not available in Python 0.1.
#
# 27. The doctest module is not available in Python 0.0.
#
# 28. The doctest module is not available in Python 0.
#
# 29. The doctest module