class Employee:
    def __init__(self, name, id):
        self.name = name
        self.id = id

    def get_info(self):
        return f"Сотрудник: {self.name}, ID: {self.id}"


class Manager:
    def __init__(self, department):
        self.department = department

    def manage_project(self):
        return f"Управляю проектами в отделе {self.department}"


class Technician:
    def __init__(self, specialization):
        self.specialization = specialization

    def perform_maintenance(self):
        return f"Выполняю техническое обслуживание по специализации: {self.specialization}"


class TechManager(Employee, Manager, Technician):
    def __init__(self, name, id, department, specialization):
        Employee.__init__(self, name, id)
        Manager.__init__(self, department)
        Technician.__init__(self, specialization)
        self.team = []

    def add_employee(self, employee):
        self.team.append(employee)
        return f"Сотрудник {employee.name} добавлен в команду"

    def get_team_info(self):
        if not self.team:
            return "В команде нет сотрудников"

        info = f"Команда менеджера {self.name}:\n"
        for emp in self.team:
            info += f"- {emp.get_info()}\n"
        return info

    def get_info(self):
        return f"Технический менеджер: {self.name}, ID: {self.id}, Отдел: {self.department}, Специализация: {self.specialization}"


emp1 = Employee("Иван Иванов", "001")
print(emp1.get_info())

mgr = Manager("IT")
print(mgr.manage_project())

tech = Technician("Сети")
print(tech.perform_maintenance())

tech_mgr = TechManager("Петр Петров", "002", "Разработка", "Базы данных")
print(tech_mgr.get_info())
print(tech_mgr.manage_project())
print(tech_mgr.perform_maintenance())

emp2 = Employee("Мария Сидорова", "003")
emp3 = Employee("Алексей Козлов", "004")

print(tech_mgr.add_employee(emp1))
print(tech_mgr.add_employee(emp2))
print(tech_mgr.add_employee(emp3))

print(tech_mgr.get_team_info())