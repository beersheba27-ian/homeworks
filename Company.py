from Employee import Employee
from custom_exceptions import *

class Company:
    #Introduce the fields required for implementation of below methods
    #Feel free to introduce any additional helper methods if needed in the class with double underscore prefix (__) as private
    #all method implementations should be as much as possible optimized 
    #Feel free to introduce additional fields and functionality providing best performance
    #All field names should have dubble uderscore prefix (__) for designating private access
    __employees: dict[int, Employee]

    def __init__(self) -> None:
        self.__employees = {}

    def add_employee(self, empl: Employee)->None:
        """
        adds new Employee object
        in the case an Employee with empl.id already exists
         it raises Exception EmployeeAlreadyExistsError
        """
        if empl.id in self.__employees.keys():
            raise EmployeeAlreadyExistsError(empl.id)
        self.__employees[empl.id] = empl
        
    def get_employee(self, id: int) -> Employee|None:
        """
        returns employee by a given ID
        If such employee doesn't exists it returns None
        """ 
        return self.__employees.get(id)
    
    def remove_employee(self, id: int) -> Employee:
        """
        removes employee by a given ID
        If an employee with a given ID doesn't exist, it raises EmployeeNotFoundError
        """
        try:
            return self.__employees.pop(id)
        except KeyError:
            raise EmployeeNotFoundError(id) from None

    def get_all_employees(self) -> list[Employee]:
        """
        returns list of all employees 
        If none exists it returns empty list
        """
        return list(self.__employees.values())

    def get_employees_department(self, dep:str) -> list[Employee]:
        """
        returns list of employees working in a given department
        """ 
        return [x for x in self.__employees.values() if x.department == dep]
    
    def get_departments(self)  -> list[str]:
        """
        returns list of departments in which at least one employee works
        """ 
        return list({x.department for x in self.__employees.values()})
        
    def salary_budget(self) -> int:
        """
        returns total salary of all employees
        """        
        return sum([x.salary for x in self.__employees.values()])