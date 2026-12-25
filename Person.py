from dataclasses import dataclass
from datetime import date
@dataclass(order=True, kw_only=True)
class Person:
    id: int
    name: str
    birthdate: date
   