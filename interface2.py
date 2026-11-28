
from abc import ABC, abstractmethod


# Interface
class ParkingInterface(ABC):

    @abstractmethod
    def get_vehicle_type(self):
        pass

    @abstractmethod
    def calculate_fee(self, hours):
        pass

    @abstractmethod
    def can_use_charging_bay(self):
        pass


# Bike Implementation
class Bike(ParkingInterface):

    def get_vehicle_type(self):
        return "Bike"

    def calculate_fee(self, hours):
        return hours * 20

    def can_use_charging_bay(self):
        return False


# Car Implementation
class Car(ParkingInterface):

    def get_vehicle_type(self):
        return "Car"

    def calculate_fee(self, hours):
        return hours * 50

    def can_use_charging_bay(self):
        return False


# Electric Vehicle Implementation
class ElectricCar(ParkingInterface):

    def get_vehicle_type(self):
        return "Electric Car"

    def calculate_fee(self, hours):
        return hours * 40

    def can_use_charging_bay(self):
        return True


# Interactive Parking System
def parking_system():

    vehicles = {
        "1": Bike(),
        "2": Car(),
        "3": ElectricCar()
    }

    print("\n===== SMART PARKING SYSTEM =====")
    print("1. Bike")
    print("2. Car")
    print("3. Electric Car")

    choice = input("\nSelect your vehicle: ")

    if choice not in vehicles:
        print("Invalid vehicle selection!")
        return

    vehicle = vehicles[choice]

    try:
        hours = float(input("Enter parking hours: "))

        if hours <= 0:
            print("Hours must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    print("\n===== PARKING RECEIPT =====")
    print("Vehicle:", vehicle.get_vehicle_type())
    print("Parking Duration:", hours, "hours")
    print("Parking Fee: ৳", vehicle.calculate_fee(hours))

    if vehicle.can_use_charging_bay():
        print("Charging Bay: Available")
    else:
        print("Charging Bay: Not Available")

    print("Parking Gate: OPEN")


if __name__ == "__main__":
    parking_system()
