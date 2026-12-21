from dataclasses import dataclass
from utils import number_month_to_string as nmts
from datetime import date

@dataclass
class Date:
    day: str = ""
    month: str = ""
    year: str = ""

    def __str__(self):
        return f"{self.day} de {nmts(self.month)} del {self.year}"

    def dif(self, date2: Date):
        return (date(int(self.year), int(self.month), int(self.day)) - date(int(date2.year), int(date2.month), int(date2.day))).days * -1

    def from_date(self, date: date):
        self.day = str(date.day)
        self.month = str(date.month)
        self.year = str(date.year)
