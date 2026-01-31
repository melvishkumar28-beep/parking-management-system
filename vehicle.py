from abc import ABC, abstractmethod

# Abstract Vehicle Class
class Vehicle(ABC):
    def __init__(self, vehicle_id):
        self.vehicle_id = vehicle_id

    @abstractmethod
    def get_rate(self):
        pass

# Child Classes
class Car(Vehicle):
    def get_rate(self):
        return 5  # per hour

class Bike(Vehicle):
    def get_rate(self):
        return 2  # per hour

class Truck(Vehicle):
    def get_rate(self):
        return 10  # per hour
