from collections import UserDict
from datetime import date, datetime, timedelta
import pickle

from .record import Record
from .constants import *


class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.get(name)

    def delete(self, name):
        self.data.pop(name)

    def __str__(self):
        message = ""
        for name in self.data:
            message += f"{self.data[name]} \n"
        return message
    
    def save_data(book, filename="addressbook.pkl"):
        with open(filename, "wb") as f:
            pickle.dump(book, f)

    def load_data(filename="addressbook.pkl"):
        try:
            with open(filename, "rb") as f:
                return pickle.load(f)
        except FileNotFoundError:
            return AddressBook()

    def get_upcoming_birthdays(self):
        users_to_congratulate = []

        from_date = datetime.today().date()
        to_date = from_date + timedelta(days=RANGE_IN_DAYS_FOR_CALCULATION)

        for name in self.data:
            birthday = self.data[name].birthday.value.date()
            calculated_congratulation_date = date(
                from_date.year, birthday.month, birthday.day
            )

            if calculated_congratulation_date < from_date:
                calculated_congratulation_date = calculated_congratulation_date = (
                    calculated_congratulation_date.replace(
                        year=calculated_congratulation_date.year + 1
                    )
                )

            if calculated_congratulation_date > to_date:
                continue

            if DAY_OF_WEEK_SATURDAY == calculated_congratulation_date.isoweekday():
                calculated_congratulation_date = (
                    calculated_congratulation_date + timedelta(days=2)
                )

            if DAY_OF_WEEK_SANDAY == calculated_congratulation_date.isoweekday():
                calculated_congratulation_date = (
                    calculated_congratulation_date + timedelta(days=1)
                )

            users_to_congratulate.append(
                {
                    "name": name,
                    "congratulation_date": calculated_congratulation_date.strftime(
                        "%Y.%m.%d"
                    ),
                }
            )

        return users_to_congratulate
