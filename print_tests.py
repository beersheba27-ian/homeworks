from unittest_print import print_test, print_results
from Company import Company
from Employee import Employee
from custom_exceptions import *
from datetime import date

def make_employee(id: int, department: str, salary: int) -> Employee:
    return Employee(
        id=id,
        name=f"Employee {id}",
        birthdate=date(date.today().year - 30, 1, 1),
        department=department,
        salary=salary,
    )


def safely(action):
    try:
        return action()
    except Exception as error:
        return type(error)


employee1 = make_employee(1, "Engineering", 70000)
employee2 = make_employee(2, "Sales", 50000)
employee3 = make_employee(3, "Engineering", 0)
employee0 = make_employee(0, "Support", 1000)

uninitialized_company = Company()
print_test(
    "A new company should have no employees",
    [],
    uninitialized_company.get_all_employees(),
)

company = Company()
print_test("Empty employee list", [], company.get_all_employees())
print_test("Empty department list", [], company.get_departments())
print_test("Empty salary budget", 0, company.salary_budget())
print_test("Missing employee returns None", None, company.get_employee(99))
print_test("Missing department returns empty list", [], company.get_employees_department("HR"))
print_test(
    "Removing a missing employee raises EmployeeNotFoundError",
    EmployeeNotFoundError,
    safely(lambda: company.remove_employee(99)),
)

print_test("Adding an employee returns None", None, company.add_employee(employee1))
print_test("Added employee can be retrieved", employee1, company.get_employee(1))
print_test(
    "Adding the same ID raises EmployeeAlreadyExistsError",
    EmployeeAlreadyExistsError,
    safely(lambda: company.add_employee(make_employee(1, "Support", 30000))),
)
print_test("Duplicate ID leaves original employee unchanged", employee1, company.get_employee(1))
print_test("Adding employee with ID zero", None, company.add_employee(employee0))
print_test("Employee with ID zero can be retrieved", 0, company.get_employee(0).id) # type: ignore

print_test(
    "All employees are returned in insertion order",
    [employee1, employee0, employee2, employee3],
    (company.add_employee(employee2), company.add_employee(employee3), company.get_all_employees())[-1],
)
print_test(
    "Department filter returns every matching employee",
    [employee1, employee3],
    company.get_employees_department("Engineering"),
)
print_test(
    "Department list contains each department once",
    ["Engineering", "Sales", "Support"],
    sorted(company.get_departments()),
)
print_test(
    "Salary budget includes all employee salaries",
    121000,
    company.salary_budget(),
)
print_test(
    "Removing an employee returns it and removes it from the company",
    (employee2, None),
    (company.remove_employee(2), company.get_employee(2)),
)
print_test(
    "Removing the same employee again raises EmployeeNotFoundError",
    EmployeeNotFoundError,
    safely(lambda: company.remove_employee(2)),
)

print_results()
