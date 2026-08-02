from dataclasses import dataclass
import datetime as dt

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
    ):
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
):
    pass