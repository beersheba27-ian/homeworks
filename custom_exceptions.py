class EmployeeNotFoundError(KeyError):
    def __init__(self, id):
        self.message = f"Employee with ID {id} not found"
        super().__init__(self.message)

class EmployeeAlreadyExistsError(ValueError):
    def __init__(self, id):
        self.message = f"Employee with ID {id} already exist"
        super().__init__(self.message)

class InvalidAgeError(ValueError):
    def __init__(self):
        self.message = f"Invalid age"
        super().__init__(self.message)