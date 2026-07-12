import datetime as dt
from dateutil.relativedelta import relativedelta


def end_of_quarter(
    start_date: dt.date = dt.date.today()
) -> dt.date:
    """
    Takes a date and finds the end date of that financial quarter.
    If input date is the end of the quarter, it finds the end of the next 
    quarter.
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

    if start_date == theoretical_end_quarter:
        three_months_later = theoretical_end_quarter + relativedelta(months=3)
        new_end_month = three_months_later.month
        if new_end_month in [6, 9]:
            new_end_day = 30
        else:
            new_end_day = 31
        return dt.date(three_months_later.year, new_end_month, new_end_day)
    else:
        return theoretical_end_quarter


