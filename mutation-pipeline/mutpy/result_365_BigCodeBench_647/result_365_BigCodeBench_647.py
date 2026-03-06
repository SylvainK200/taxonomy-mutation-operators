import pytz
from dateutil.parser import parse
from datetime import datetime

def task_func(date_str, from_tz, to_tz):
    # Parse the date string into a datetime object
    naive_datetime = parse(date_str)
    
    # Localize the datetime to the from_tz timezone
    from_timezone = pytz.timezone(from_tz)
    localized_datetime = from_timezone.localize(naive_datetime)
    
    # Convert the localized datetime to the to_tz timezone
    to_timezone = pytz.timezone(to_tz)
    converted_datetime = localized_datetime.astimezone(to_timezone)
    
    # Get the current time in the to_tz timezone
    current_time_in_to_tz = datetime.now(to_timezone)
    
    # Calculate the difference in seconds
    time_difference = (current_time_in_to_tz - converted_datetime).total_seconds()
    
    # Return the time difference as an integer
    return int(time_difference)

# Example usage
print(task_func('2022-10-22 11:59:59', 'UTC', 'America/Chicago'))