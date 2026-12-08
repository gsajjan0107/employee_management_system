from employee import Employee

class EmployeesManager:
    def __init__(self):
        self.employees = []
        self.emp_id = 0

    def add_employee(self, name, age, salary):
        self.emp_id += 1
        emp = Employee(self.emp_id, name, age, salary)
        self.employees.append(emp)

    def list_employees(self):
        if not self.employees:
            print("\nEmployee list is empty!")
        else:
            for emp in self.employees:
                print(emp)

    def find_employee_by_id(self, emp_id):
        for emp in self.employees:
            if emp.id == emp_id:
                return emp
        return None

    def remove_employee_by_id(self, emp_id):
        emp = self.find_employee_by_id(emp_id)
        if emp:
            self.employees.remove(emp)
            print(f"Removed employee {emp.name} with id #{emp.id}")
        else:
            print(f"Employee with id {emp_id} not found.")


    def update_employee_salary_by_id(self, emp_id, salary):
        emp = self.find_employee_by_id(emp_id)
        if emp:
            emp.salary = salary
            print(f"Updated employee salary.")
        else:
            print(f"Employee with id {emp_id} not found.")