from typing import Dict, Any
import streamlit as st

import calendar
import datetime as dt
from dateutil.relativedelta import relativedelta

import src.date_utils as dutils


def update_state(
    name_of_state: str,
    new_value_for_state: type[Any]
):
    """
    A function to update the session_state
    name_of_state: the key for the session state
    new_value_for_state: what you would like to update it to
    """
    st.session_state[name_of_state] = new_value_for_state


def switch_tab(tab):
        st.session_state.step = tab
        

def clear_all_states() -> None:
    '''
    Start the process again
    '''
    for key in st.session_state.keys():
        del st.session_state[key]


def timings_go_box() -> Dict:
    """
    A box where user chooses which days the rota will cover by submitting 
    various paramters.
    Returns a dictionary.
    """

    rota_ingredients = {}

    start_date = st.date_input(
        label="Start date",
        min_value="today",
        max_value=dt.date.today() + relativedelta(months=24),
        key="rota_start_date",
        help="""
When should your rota start? 
You can plan this up to 3 months in advance.
"""
    )

    end_date = st.date_input(
        label="End date",
        value=dutils.end_of_quarter(start_date),
        min_value=start_date + relativedelta(days=1),
        max_value=start_date + relativedelta(months=24),
        key="rota_end_date",
        help="""
What date does your rota go up to? 
Remember not to plan too far ahead if things are likely to change.
"""
    )

    rota_ingredients['start_date'] = start_date
    rota_ingredients['end_date'] = end_date
    
    day_dict = {}
    all_days_of_week = dict(zip(range(7), calendar.day_name))
    for day_num, day_name in all_days_of_week.items():
        if day_num > 4:
            default_day = False
        else:
            default_day = True

        day_dict[day_num] = st.checkbox(
            label=day_name,
            value=default_day,
            key=f'{day_name.lower()}_selector',
            help=f"Do you want {day_name}s on your rota?"
        )

    allowed_days = []
    for day_num, allowed_bool in day_dict.items():
        if allowed_bool:
            allowed_days.append(day_num)

    if len(allowed_days) == 7:
        # if they are all ok then just return no list
        rota_ingredients['allowed_days'] = None
    elif len(allowed_days) == 0:
        st.write('You have not selected any days, so will return all days')
        rota_ingredients['allowed_days'] = None
    else:
        rota_ingredients['allowed_days'] = allowed_days
    
    st.button(
        label="Go",
        shortcut="Cmd+Shift+D", 
        icon=":material/arrow_forward:",
        on_click=update_state,
        args=['rota_dict', rota_ingredients]
    )