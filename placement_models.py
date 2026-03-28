class User:
    def __init__(self, email, password, role):
        self.email = email
        self.password = password
        self.role = role


class Company:
    def __init__(self, name, role, salary, cgpa, eligibility):
        self.name = name
        self.role = role
        self.salary = salary
        self.cgpa = cgpa
        self.eligibility = eligibility