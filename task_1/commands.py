from decorators.input_error import input_error
from models.address_book import AddressBook
from models.record import Record
from models.constants import *


def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def add_contact(args, book: AddressBook):
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message


@input_error
def change_contact(args, book: AddressBook):
    name, oldPhone, newPhone, *_ = args
    record: Record = book.find(name)
    message = "Contact updated."
    if record is None:
        message = "Contact doesn't found."
    else:
        record.edit_phone(oldPhone, newPhone)
    return message


@input_error
def show_phone(args, book: AddressBook):
    name, *_ = args
    record: Record = book.find(name)
    if record is None:
        message = "Contact doesn't found."
    else:
        message = record.phones
    return message

@input_error
def add_birthday(args, book: AddressBook):
    name, birthday, *_ = args
    record: Record = book.find(name)
    message = "Birthday set to the contact"
    if record is None:
        message = "Contact doesn't found."
    else:        
        record.add_birthday(birthday)        
    return message


@input_error
def show_birthday(args, book: AddressBook):
    name, *_ = args
    record: Record = book.find(name)
    message = ""
    if record is None:
        message = "Contact doesn't found."
    else:        
        message = f"{name}'s birthday: {record.birthday}"
    return message

def birthdays(book: AddressBook):
    return book.get_upcoming_birthdays()

def show_all(contacts):
    return f"{contacts}"
