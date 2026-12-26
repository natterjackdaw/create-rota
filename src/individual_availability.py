import calendar
from collections import defaultdict
from dataclasses import dataclass, field
import datetime as dt
import pandas as pd
import random
from typing import List, Dict


@dataclass
class person:
    """
    Details about a person
    TODO: add unavailable and fte to code
    """
    name: str
    days_available: list = field(default_factory=list)
    unavailable: list = field(default_factory=list)
    fte: float = 1.0
 
    def __post_init__(self):
        self._validate_full_time_equivalent_val()

    def _validate_full_time_equivalent_val(self):
        """
        FTE needs to be between 0.0 and 1.0
        """
        if 0.0 <= self.fte <= 1.0 == False:
            raise ValueError(
                f"{self.fte} needs to be a value between 0 and 1."
                "For example, if someone does:"
                "1 hour per week (where full time is 40 hours), they would have the value 0.025"
                "37.5 hours per week (where full time is 37.5 hours), they would have the value 1.0"
            )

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
            self.unavailable.extend(date_unavailable)
        else:
            raise TypeError('unavailable should be datetime.date type or list')


def df_to_person_list(
    people_df: pd.DataFrame
) -> List[person]:
    """
    Go from a dataframe with people's details to a list
    of people using the person class.
    people_df needs the columns Name and days of the week.
    TODO: future work needs to use unavailable and fte, for now use default
    """
    day_name_columns = [
        dname for dname
        in calendar.day_name
        if dname in people_df.columns
    ]

    people = []
    for index, row in people_df.iterrows():
        days_available = []
        for dname in day_name_columns:
            if row[dname] == True:
                days_available.append(list(calendar.day_name).index(dname))
        
        people.append(person(name=row["Name"], days_available=days_available))

    return people


# def iterrows_people(
#     df: pd.DataFrame,
#     days_of_week_cols: List[str],
#     name_col: str = "name"
# ):
#     """
#     Loops through the availability table
#     to produce people
#     TODO: add unavailable and fte to code
#     TODO: delete this commented out code unless I find a use
#     """
#     nrows = len(df.index)
#     people = []
#     for i in range(nrows):
#         row = next(df.iterrows())
#         name = row[name_col]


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


def assign_randomly(
    date_dict: Dict[dt.date, str],
    num_people_per_day: int = 1
) -> pd.DataFrame:
    """Assign available people to a date.
    date_dict: a dictionary of dates with number of people available
    num_people_per_day: number of people assigned to each date 
    (default is 1 person)
    """
    dict4df = defaultdict(list)


    for key in date_dict.keys():
        
        dict4df['Date'].append(key)
        possible_people = date_dict[key]

        # if you only need one person per day
        if num_people_per_day == 1:
            random_person = random.choice(possible_people)
            dict4df["Person"].append(random_person)

        else:
            # more than one person
            for i in range(num_people_per_day):

                person_col_name = f"Person {i+1}"
                random_index = random.randrange(len(possible_people))
                random_person = possible_people.pop(random_index)
                dict4df[person_col_name].append(random_person)

    return pd.DataFrame(dict4df)


def assign_randomly_fairer(
    date_dict: Dict[dt.date, str],
    people: List[person],
    num_people_per_day: int = 1
):
    pass