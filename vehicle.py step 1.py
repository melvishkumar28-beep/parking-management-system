# ==========================
# Step 1: Vehicle Classes
# ==========================

class Vehicle:
    def __init__(self, plate_number):
        self.__plate_number = plate_number  # Encapsulation

    def get_plate_number(self):
        return self.__plate_number

    def get_hourly_rate(self):
        raise NotImplementedError("Subclasses must implement this method")


class Car(Vehicle):
    def get_hourly_rate(self):
        return 5


class Bike(Vehicle):
    def get_hourly_rate(self):
        return 2


class Truck(Vehicle):
    def get_hourly_rate(self):
        return 8
