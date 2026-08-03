from dataclasses import dataclass
import datetime as dt
import pandas as pd
from typing import List


@dataclass
class person:
    '''
    Details about a person
    '''
    name: str
    days_available: List[str]
    fte: float = 1.0
    unavailable: List[dt.date] = []
    
    
    def add_leave(
            self,
            date_unavailable: dt.date | List[dt.date]
    ) -> None:
        '''
        Add dates that they are unavailable after init
        '''
        if isinstance(date_unavailable, dt.date): 
            self.unavailable.append(date_unavailable)
        elif isinstance(date_unavailable, list):
            self.unavailable.expand(date_unavailable)
        else:
            raise TypeError('unavailable should be datetime.date type or list')


def dates_with_availability(
    dates_in_rota: List[dt.date],
    people: List[person]
) -> Dict[dt.date, str]:
    '''
    Returns a dictionary of dates and names
    '''

    # inefficient - improve later?
    output = {}

    for d in dates_in_rota:

        day = d.weekday()
        options = []
        for p in people:
            if day not in p.days_available:
                continue
            if d in p.unavailable:
                continue
            options.append(p.name)
        output[d] = options

    return output