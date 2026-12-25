class Company:
    #TODO
    #Introduce the fields required for implementation of below methods
    #Feel free to introduce any additional helper methods if needed in the class with double underscore prefix (__) as private
    #all method implementations should be as much as possible optimized 
    #Feel free to introduce additional fields and functionality providing best performance
    #All field names should have dubble uderscore prefix (__) for designating private access
    def add_employee(empl)->None:
        """
        adds new Employee object
        in the case an Employee with empl.id already exists
         it raises Exception EmployeeAlreadyExistsError
        """
    def get_employee(id: int) -> Employee|None:
        """
        returns employee by a given ID
        If such employee doesn't exists it returns None
        """ 
    def remove_employee(id: int) -> Employee:
        """
        removes employee by a given ID
        If an employee with a given ID doesn't exist, it raises EmployeeNotFoundError
        """
    def get_all_employees() -> list[Employee]:
        """
        returns list of all employees 
        If none exists it returns empty list
        """
    def get_employees_department(dep:str) -> list[Employee]:
        """
        returns list of employees working in a given department
        """ 
    def get_departments()  -> list[str]:
        """
        returns list of departments in which at least one employee works
        """ 
    def salary_budget() -> int:
        """
        returns total salary of all employees
        """        