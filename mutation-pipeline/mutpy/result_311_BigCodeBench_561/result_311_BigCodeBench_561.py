import pytz
from dateutil import parser

def task_func(date_str, from_tz, to_tz):
    """
    Converts a date time from one timezone to another.

    Parameters:
    date_str (str): The date string in "yyyy-mm-dd hh:mm:ss" format.
    from_tz (str): The timezone of the given date string.
    to_tz (str): The timezone to which the date should be converted.

    Returns:
    str: The converted datetime string in "yyyy-mm-dd hh:mm:ss" format.
    """
    # Parse the date string into a datetime object
    naive_datetime = parser.parse(date_str)
    
    # Localize the naive datetime to the source timezone
    from_timezone = pytz.timezone(from_tz)
    localized_datetime = from_timezone.localize(naive_datetime)
    
    # Convert the localized datetime to the target timezone
    to_timezone = pytz.timezone(to_tz)
    converted_datetime = localized_datetime.astimezone(to_timezone)
    
    # Format the converted datetime back to a string
    return converted_datetime.strftime('%Y-%m-%d %H:%M:%S')

# Example usage
print(task_func('2022-03-01 12:00:00', 'UTC', 'America/New_York'))