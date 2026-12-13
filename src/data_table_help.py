import calendar
import datetime as dt
import pandas as pd
from typing import List

import streamlit as st


# def create_empty_table_from_dates(
#     dates: List[dt.date]
# ) -> pd.DataFrame:
#     """
#     Returns a table with the following columns:
#      * date: dates
#     The idea is that the user will populate/customise this later.
#     """
#     df = pd.DataFrame({
#         "Date": dates
#     })

#     return df

def date_toggle(
    date_list: List[dt.date]
) -> List[dt.date]:
    """
    From a list of dates, gives the user a change to select them
    date_list: initial list of dates
    Returns a list of dates, with unselected ones removed.
    """
    date_selection = {}
    for date in date_list:

        date_str = date.strftime("%a %d %b %Y")
        date_selection[date] = st.checkbox(
            label=date_str, value=True
        )

    return [
        k for k, v 
        in date_selection.items()
        if v == True
    ]


def add_empty_table_for_people_details(
    days_of_the_week: List[str],
) -> pd.DataFrame:
    """Creates an empty dataframe for names and days that they are available
    days_of_the week controls rows: e.g., "Monday", "Tuesday"...
    number_of_rows depends on number of people available for the rota.

    """
    # each row defined by dictionary
    fake_names = ['Blossom', 'Bubbles', 'Buttercup']
    data = []
    for i in range(len(fake_names)):
        row_dict = {
            "Name": fake_names[i]
        }
        for day_number in days_of_the_week:
            day_name = calendar.day_name[day_number]
            row_dict[day_name] = True
        data.append(row_dict)

    return pd.DataFrame(data)
    