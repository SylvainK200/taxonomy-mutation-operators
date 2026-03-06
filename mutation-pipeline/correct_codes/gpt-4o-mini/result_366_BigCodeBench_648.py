from dateutil.parser import parse
from datetime import timedelta

def task_func(date_str):
    """
    Get the next business day (Mon-Fri) after a certain date string.

    Parameters:
    date_str (str): The date string in "yyyy-mm-dd" format.

    Returns:
    datetime: The datetime object of the next business day.
    """
    # Parse the date string into a datetime object
    date = parse(date_str)
    
    # Calculate the next day
    next_day = date + timedelta(days=1)
    
    # Check if the next day is a weekend (Saturday or Sunday)
    while next_day.weekday() >= 5:  # 5 is Saturday, 6 is Sunday
        next_day += timedelta(days=1)
    
    return next_day

# Example usage:
# print(task_func('2022-10-22'))  # Output: datetime.datetime(2022, 10, 24, 0, 0)
# print(task_func('2022-10-28'))  # Output: datetime.datetime(2022, 10, 31, 0, 0)