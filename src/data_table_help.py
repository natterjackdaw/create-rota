import datetime as dt
import pandas as pd
from typing import List


def create_empty_table_from_dates(
    dates: List[dt.date]
):
    """
    Returns a table with the following columns:
     * date: dates
     * name: empty
    The idea is that the user will populate/customise this later.
    """
    df = pd.DataFrame({
        "Date": dates
    })

    df['Name'] = None

    return df