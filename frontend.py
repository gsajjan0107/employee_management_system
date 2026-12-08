from employees_manager import EmployeesManager

class FrontendManager:
    def __init__(self):
        self.employees_manager = EmployeesManager()

    def show_options(self):
        print("\nMain Menu: ")
        options = [
            "Add a new employee",
            "List all employees",
            "Remove employee by ID",
            "Update employee salary by ID",
            "Exit"
        ]
        for slno, option in enumerate(options, 1):
            print(f"{slno}. {option}")

        return options

    def run(self):
        while True:
            options = self.show_options()
            msg = f'\nEnter your choice (1 - {len(options)}): '
            choice = validate_int_input(msg, 1, len(options))

            if choice == 1:

                name = input("Enter employee name: ").strip()
                if not name:
                    print("Employee name cannot be empty.")
                    continue

                age = validate_int_input("Enter employee age: ", 18, 100)
                salary = validate_int_input("Enter employee salary: ", 10000)
                self.employees_manager.add_employee(name, age, salary)
                print(f"Employee {name} added!")

            elif choice == 2:
                self.employees_manager.list_employees()

            elif choice == 3:
                emp_id = validate_int_input("Enter employee id: ", 1)
                self.employees_manager.remove_employee_by_id(emp_id)

            elif choice == 4:
                emp_id = validate_int_input("Enter employee id: ", 1)
                salary = validate_int_input("Enter employee salary: ", 10000)
                self.employees_manager.update_employee_salary_by_id(emp_id, salary)

            elif choice == 5:
                break


def validate_int_input(msg, start=0, end=None):
        while True:
            inp = input(msg)

            if not inp.isdecimal():
                print("Invalid input. Try again!")
                continue

            inp = int(inp)

            if inp < start or (end is not None and inp > end):
                print("Invalid range. Try again!")
                continue

            return inp
