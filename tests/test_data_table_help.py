import datetime as dt
import pandas as pd

import pytest

import src.data_table_help as dth


def basic_test_create_empty_table_from_dates():

    random_dates = [
        dt.date(2026,7,7),
        dt.date(2036,7,17),
        dt.date(2000,4,24),
        None
    ]

    empty_names = [
        None for i in range(len(random_dates))
    ]

    expected = pd.DataFrame({
        "Date": random_dates,
        "Name": empty_names
    })

    assert expected == dth.create_empty_table_from_dates(random_dates)