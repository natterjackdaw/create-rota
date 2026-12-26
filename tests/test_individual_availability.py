import datetime as dt
import pandas as pd

from src.individual_availability import (
    person, dates_with_availability, 
    df_to_person_list, assign_randomly
)


def test_person():

    bob = person(
        name='Bob',
        days_available=[0,6],
        fte=0.6
    )

    bob.add_leave(dt.date(2026,5,2))

    kim = person(
        name='Kim',
        days_available=[0,1,2,3],
        unavailable=[dt.date(2026,5,17)]
    )

    kim.add_leave([dt.date(2026,12,24), dt.date(2026,12,27)])

    assert bob.unavailable == [dt.date(2026,5,2)]

    assert kim.unavailable == [
        dt.date(2026,5,17), dt.date(2026,12,24), dt.date(2026,12,27)
    ]




def test_df_to_person_list():

    df_input = pd.DataFrame({
        "Name": ["Sauron", "Gandalf"],
        "Monday": [False, True],
        "Tuesday": [True, True]
    })

    expected = [
        person("Sauron", [1]),
        person("Gandalf", [0, 1])
    ]

    assert df_to_person_list(df_input) == expected


def test_dates_with_availability():

    max = person(
        name='Frodo',
        days_available=[0,2,3,4,5,6], # not Tuesday
        unavailable=[dt.date(2026,8,3)] # Monday
    )

    sam = person(
        name='Sam',
        days_available=[1,2,3], # Tue, Wed, Thu
        unavailable=[dt.date(2026,8,4)] # Tuesday 
    )

    ali = person(
        name='Legolas',
        days_available=[0,4,5], # Mon, Fri, Sat
        unavailable=[dt.date(2026,8,7)] # Friday
    )

    dates_to_fill = [
        dt.date(2026,8,3),
        dt.date(2026,8,4),
        dt.date(2026,8,5),
        dt.date(2026,8,6),
        dt.date(2026,8,7),
        dt.date(2026,8,8),
        dt.date(2026,8,9)
    ]

    expected = {
        dt.date(2026,8,3): ['Legolas'],
        dt.date(2026,8,4): [],
        dt.date(2026,8,5): ['Frodo', 'Sam'],
        dt.date(2026,8,6): ['Frodo', 'Sam'],
        dt.date(2026,8,7): ['Frodo'],
        dt.date(2026,8,8): ['Frodo', 'Legolas'],
        dt.date(2026,8,9): ['Frodo']
    }

    actual = dates_with_availability(
        dates_to_fill,
        [max, sam, ali]
    )

    assert expected == actual


def test_assign_randomly():

    input = {
        dt.date(2026,8,5): ['Frodo', 'Sam', 'Boromir'],
        dt.date(2026,8,6): ['Frodo', 'Sam', 'Aragorn', 'Legolas', 'Gimli'],
        dt.date(2026,8,7): ['Frodo','Legolas', 'Gimli'],
        dt.date(2026,8,8): ['Frodo', 'Golumn', 'Legolas', 'Gimli'],
        dt.date(2026,8,9): ['Frodo', 'Sam', 'Pippin', 'Merry']
    }

    # test that the correct number of columns created

    df_test_1 = assign_randomly(input, 1)
    assert len(df_test_1.columns) == 2

    df_test_2 = assign_randomly(input, 2)
    assert len(df_test_2.columns) == 3

