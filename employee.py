class Employee:
    def __init__(self, id, name, age, salary):
        self.id = id
        self.name = name
        self.age = age
        self.salary = salary

    def __str__(self):
        return f"Employee ID #{self.id}: {self.name}, {self.age} years old with a salary of {self.salary}"

    def __repr__(self):
        return f"Employee(id={self.id}, name={self.name!r}, age={self.age}, salary={self.salary})"