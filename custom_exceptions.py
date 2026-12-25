class EmployeeNotFoundError(KeyError):
    def __init__(self, id: int):
        self.message = f"Employee with ID {id} not found"
        super().__init__(self.message)

class EmployeeAlreadyExistsError(ValueError):
    def __init__(self, id: int):
        self.message = f"Employee with ID {id} already exist"
        super().__init__(self.message)

class InvalidAgeError(ValueError):
    def __init__(self, age: int):
        from Employee import Employee
        self.message = f"Age ({age}) should be not less than {Employee.MIN_AGE}\
            and not greater than {Employee.MAX_AGE}"
        super().__init__(self.message)