import pandas as pd
from datetime import datetime, timedelta
import holidays

def task_func(start_date=datetime(2023, 1, 1), end_date=datetime(2023, 12, 31), country='US'):
    # Validate input dates
    if not isinstance(start_date, datetime):
        raise ValueError("start_date must be a datetime object.")
    if not isinstance(end_date, datetime):
        raise ValueError("end_date must be a datetime object.")
    if start_date > end_date:
        raise ValueError("start_date must be before or equal to end_date.")

    # Generate a range of dates between start_date and end_date
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')

    # Fetch public holidays for the specified country
    country_holidays = holidays.CountryHoliday(country, years=start_date.year)

    # Filter out weekends and holidays
    business_days = [
        date for date in date_range
        if date.weekday() < 5 and date not in country_holidays
    ]

    return business_days

# Example usage
if __name__ == "__main__":
    business_days = task_func()
    print(business_days[0])  # Output: 2023-01-02 00:00:00 (since Jan 1, 2023 is a Sunday)