import psutil
import platform

def task_func():
    """
    Obtain system details, including operating system, architecture, and memory usage.
    
    This function gathers information about the system's operating system, architecture,
    and memory usage. It calculates the percentage of used memory by comparing the total
    and currently used memory. The gathered details are then returned in a dictionary 
    format with specific keys for each piece of information.
    
    Returns:
    dict: A dictionary containing:
        - 'OS': Operating System name (e.g., 'Windows', 'Linux').
        - 'Architecture': System architecture (typically first item from platform.architecture(), e.g., '64bit').
        - 'Memory Usage': Formatted string representing the percentage of memory currently in use, 
                            calculated as (used memory / total memory) * 100.
  
    Requirements:
    - platform
    - psutil

    Examples:
    >>> system_info = task_func()
    >>> isinstance(system_info, dict)
    True
    >>> 'OS' in system_info
    True
    >>> 'Architecture' in system_info
    True
    >>> 'Memory Usage' in system_info
    True
    """
    # Get the operating system name
    os_name = platform.system()

    # Get the system architecture
    architecture = platform.architecture()[0]

    # Get memory usage details
    memory_info = psutil.virtual_memory()
    memory_usage_percentage = (memory_info.used / memory_info.total) * 100

    # Create a dictionary with the gathered information
    system_info = {
        'OS': os_name,
        'Architecture': architecture,
        'Memory Usage': f"{memory_usage_percentage:.2f}%"
    }

    return system_info

# Example usage
if __name__ == "__main__":
    system_info = task_func()
    print(system_info)