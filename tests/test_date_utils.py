import pytest
import datetime as dt
import src.date_utils as dutil


eoq_test = [
    (dt.date(2025,1,10), dt.date(2025,3,31)),
    (dt.date(2025,12,31), dt.date(2026,3,31,)),
    (dt.date(2050,8,30), dt.date(2050,9,30))

]
@pytest.mark.parametrize("input, expected", eoq_test)
def test_end_of_quarter(input, expected):

    actual = dutil.end_of_quarter(input)

    assert actual == expected