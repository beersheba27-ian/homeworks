from dataclasses import dataclass
from typing import ClassVar
from datetime import date
from Person import Person
def get_age(birthdate: date)->int:
    current = date.today()
    return current.year - birthdate.year - (
        (current.month, current.day) < (birthdate.month, birthdate.day)
    )
@dataclass
class Employee(Person):
    MIN_AGE:ClassVar[int]=18
    MAX_AGE:ClassVar[int]=75
    department: str
    salary: int
    def __post_init__(self):
      age = get_age(self.birthdate)
      print("age=", age)
      if  age < Employee.MIN_AGE or age > Employee.MAX_AGE:
         raise ValueError(f"age ({age}) should be not less than {Employee.MIN_AGE}\
 and not greater than {Employee.MAX_AGE}")
    