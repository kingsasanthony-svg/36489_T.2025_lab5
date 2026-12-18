import re


class Student:
    def __init__(self, name, reg_no, year=1):
        self.name = name          # all three go through the setters
        self.reg_no = reg_no
        self.year = year

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        value = " ".join(value.split())
        if len(value) < 2:
            raise ValueError("Name must have at least 2 letters")
        self.__name = value.title()

    @property
    def reg_no(self):
        return self.__reg_no

    @reg_no.setter
    def reg_no(self, value):
        if not re.fullmatch(r"\d{5}/T\.\d{4}", str(value)):
            raise ValueError(f"Invalid registration number: {value}")
        self.__reg_no = value

    @property
    def year(self):
        return self.__year

    @year.setter
    def year(self, value):
        if value not in (1, 2, 3, 4):
            raise ValueError("Year must be 1 to 4")
        self.__year = value


s = Student(" amina hassan ", "35101/T.2026")
print(f"{s.name} | {s.reg_no} | year {s.year}")

s.year = 2
print(f"Now year {s.year}")

for attr, bad in (("name", " J "), ("reg_no", "ARU/2026/001"), ("year", 5)):
    try:
        setattr(s, attr, bad)
    except ValueError as e:
        print(f"Rejected: {e}")

try:
    Student("Juma", "3521/T.2026")
except ValueError as e:
    print(f"Rejected: {e}")

print(f"{s.name} | {s.reg_no} | year {s.year}")
