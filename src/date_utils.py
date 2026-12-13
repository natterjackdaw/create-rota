import datetime as dt
from dateutil.relativedelta import relativedelta
from typing import List


def end_of_quarter(
    start_date: dt.date = dt.date.today(),
    min_days_to_return_end_of_next_quarter: int = 14
) -> dt.date:
    """
    Takes a date and finds the end date of that financial quarter.
    If input date is near the end of the quarter, it finds the end of the next 
    quarter.
    min_days_to_return_end_of_next_quarter defines how many days from the
    end of the current quarter until it returns the end of the next quarter.
    """
    m = start_date.month

    if m < 4:
        # fourth financial quarter (Jan - Mar)
        end_day = 31
        end_month = 3
    elif m < 7:
        # first financial quarter (Apr - June)
        end_day = 30
        end_month = 6
    elif m < 10:
        # second financial quarter (July - Sep)
        end_day = 30
        end_month = 9
    else:
        end_day = 31
        end_month = 12

    theoretical_end_quarter = dt.date(start_date.year, end_month, end_day)
    date2compare = theoretical_end_quarter - relativedelta(days=min_days_to_return_end_of_next_quarter)

    if start_date >= date2compare:
        three_months_later = theoretical_end_quarter + relativedelta(months=3)
        new_end_month = three_months_later.month
        if new_end_month in [6, 9]:
            new_end_day = 30
        else:
            new_end_day = 31
        return dt.date(three_months_later.year, new_end_month, new_end_day)
    else:
        return theoretical_end_quarter


def return_rota_dates(
    start_date: dt.date,
    end_date: dt.date,
    allowed_days: List[int] = None
) -> List[dt.date]:
    """
    Returns a list of all dates inbetween two dates, with any days not in 
    allowed_days removed. Unless allowed_days is none, in which case, it will
    include all days of the week.
    
    allowed_days: In the input list, Monday = 0 and Sunday = 6. 
    None by default, so ignores day.
    """
    if start_date > end_date:
        raise ValueError('start_date must be before end_date')

    days_between = (end_date - start_date).days

    if allowed_days:

        if any([i for i in allowed_days]) < 0:
            raise ValueError("Cannot have a negative value in list, minimum is 1 (Monday).")
        if any([i for i in allowed_days]) > 6:
            raise ValueError("Minimum allowed allowed_day is 6 (Sunday).")
    
    rota_dates = []

    for d in range(days_between + 1):

        day2add = start_date + relativedelta(days=d)

        if allowed_days:
            # skip if day is not included
            if day2add.weekday() not in allowed_days:
                continue
        
        rota_dates.append(day2add)

    return rota_dates
