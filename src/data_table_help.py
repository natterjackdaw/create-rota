import datetime as dt
import polars as pl
from typing import List


def create_empty_from_date_list(
    dates: List[dt.date]
):
    """
    Returns a table with the following columns:
     * date: dates
     * name: empty
     * include: all True
    The idea is that the user will populate/customise this later.
    """
    df = pl.DataFrame({
        "date": dates
    })

    return df.select(
        pl.col(dates),
        pl.lit(None).alias('name'),
        pl.lit(True).alias('include')
    )