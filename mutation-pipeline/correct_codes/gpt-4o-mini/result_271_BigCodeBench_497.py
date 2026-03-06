def task_func(days_in_past=7):
    import datetime
    import pytz
    import calendar

    # Validate the input
    if not isinstance(days_in_past, int) or days_in_past < 0:
        raise ValueError("days_in_past must be a non-negative integer")

    # Get the current date in UTC
    utc_now = datetime.datetime.now(pytz.utc)

    # Calculate the date 'days_in_past' days ago
    target_date = utc_now - datetime.timedelta(days=days_in_past)

    # Get the weekday index (0=Monday, 6=Sunday)
    weekday_index = target_date.weekday()

    # Get the weekday name
    weekday_name = calendar.day_name[weekday_index]

    return weekday_name

# Example usage:
# print(task_func())  # Default 7 days ago
# print(task_func(3)) # 3 days ago