import os
import ctypes
import sys
import subprocess


def task_func(filepath):
    """
    Loads a DLL file specified by the given filepath, then retrieves and prints system information
    including system name, node name, release, version, machine, Python version, and PIP version.
    This function demonstrates the use of various system-related libraries in Python.

    The format of the printed message is:
    System: <system-name-here>
    Node Name: <node-name-here>
    Release: <release-here>
    Version: <version-here>
    Machine: <type-of-the-machine-here>
    Python Version: <python-version-here> 
    PIP Version: <pip-version-here>

    Parameters:
    filepath (str): The path of the DLL file to be loaded.

    Returns:
    str: The name of the loaded DLL file.

    Raises:
    OSError: if the input filepath is invalid or empty
    TypeError: if the input filepath is not a string
    
    Requirements:
    - ctypes
    - os
    - sys
    - subprocess

    Examples:
    >>> task_func('libc.so.6') # Doctest will vary based on the system and DLL file.
    'libc.so.6'
    >>> isinstance(task_func('libc.so.6'), str)
    True
    """
    if not filepath:
        raise OSError('Invalid filepath.')
    if not isinstance(filepath, str):
        raise TypeError('Invalid filepath.')

    # Load the DLL file.
    lib = ctypes.CDLL(filepath)

    # Retrieve and print system information.
    print('System:', os.uname().sysname)
    print('Node Name:', os.uname().nodename)
    print('Release:', os.uname().release)
    print('Version:', os.uname().version)
    print('Machine:', os.uname().machine)
    print('Python Version:', sys.version)
    print('PIP Version:', subprocess.check_output(['pip', '--version']).decode('utf-8').strip())

    return filepath


if __name__ == '__main__':
    import doctest
    doctest.testmod()

    # Test the function with a valid filepath.
    print(task_func('libc.so.6'))

    # Test the function with an invalid filepath.
    try:
        task_func('')
    except OSError as e:
        print(e)

    # Test the function with a non-string filepath.
    try:
        task_func(123)
    except TypeError as e:
        print(e)

    # Test the function with a non-existent filepath.
    try:
        task_func('non-existent-file.dll')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
    try:
        task_func('task_func.py')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
    try:
        task_func('task_func.py')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
    try:
        task_func('task_func.py')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
    try:
        task_func('task_func.py')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
    try:
        task_func('task_func.py')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
    try:
        task_func('task_func.py')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
    try:
        task_func('task_func.py')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
    try:
        task_func('task_func.py')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
    try:
        task_func('task_func.py')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
    try:
        task_func('task_func.py')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
    try:
        task_func('task_func.py')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
    try:
        task_func('task_func.py')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
    try:
        task_func('task_func.py')
    except OSError as e:
        print(e)

    # Test the function with a filepath that is not a DLL file.
