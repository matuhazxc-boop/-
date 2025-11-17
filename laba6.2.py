class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def get_info(self):
        return f"Марка: {self.make}, Модель: {self.model}"


class Car(Vehicle):
    def __init__(self, make, model, fuel_type):
        super().__init__(make, model)
        self.fuel_type = fuel_type

    def get_info(self):
        return f"Марка: {self.make}, Модель: {self.model}, Топливо: {self.fuel_type}"


vehicle = Vehicle("Камаз", "5511")
print(vehicle.get_info())

car = Car("Toyota", "Camry", "бензин")
print(car.get_info())