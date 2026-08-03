import datetime as dt

from src.individual_availability import person, dates_with_availability


def test_person():

    bob = person(
        name='Bob',
        days_available=[0,6]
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


def test_dates_with_availability():

    max = person(
        name='Max',
        days_available=[0,2,3,4,5,6], # not Tuesday
        unavailable=[dt.date(2026,8,3)] # Monday
    )

    sam = person(
        name='Sam',
        days_available=[1,2,3], # Tue, Wed, Thu
        unavailable=[dt.date(2026,8,4)] # Tuesday 
    )

    ali = person(
        name='Ali',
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
        dt.date(2026,8,3): ['Ali'],
        dt.date(2026,8,4): [],
        dt.date(2026,8,5): ['Max', 'Sam'],
        dt.date(2026,8,6): ['Max', 'Sam'],
        dt.date(2026,8,7): ['Max'],
        dt.date(2026,8,8): ['Max', 'Ali'],
        dt.date(2026,8,9): ['Max']
    }

    actual = dates_with_availability(
        dates_to_fill,
        [max, sam, ali]
    )

    assert expected == actual

