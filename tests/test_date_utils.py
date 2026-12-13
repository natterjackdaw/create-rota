import pytest

import datetime as dt

import src.date_utils as dutil


eoq_test = [
    (dt.date(2025,1,10), dt.date(2025,3,31)),
    (dt.date(2025,12,31), dt.date(2026,3,31,)),
    (dt.date(2050,8,30), dt.date(2050,9,30)),
    (dt.date(2029,3,25), dt.date(2029,6,30)) # should test the other param

]
@pytest.mark.parametrize("input, expected", eoq_test)
def test_end_of_quarter(input, expected):

    actual = dutil.end_of_quarter(input)

    assert actual == expected


@pytest.mark.parametrize(
    "start_date,end_date,allowed_days,expected",  
    [
        pytest.param(
            dt.date(2026,7,13), dt.date(2026,7,14), 
            None,
            [dt.date(2026,7,13), dt.date(2026,7,14)],
            id="two days",
        ),   
        pytest.param(
            dt.date(2026,7,13), dt.date(2026,7,19), 
            [2, 4],
            [dt.date(2026,7,15), dt.date(2026,7,17)],
            id="Wed Fri",
        ),
    ]
)
def test_return_rota_dates(start_date, end_date, allowed_days, expected):
    
    actual = dutil.return_rota_dates(start_date, end_date, allowed_days)

    assert actual == expected