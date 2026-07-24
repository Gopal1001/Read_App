import email
from os import name


class Booking:

    def __init__(self, name, email, country, phone, date_year):
        self.name = name
        self.email = email
        self.country = country
        self.phone = phone
        self.date_year = date_year