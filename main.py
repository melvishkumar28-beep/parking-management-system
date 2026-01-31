from vehicle import Car, Bike, Truck
from pricing import PeakPricing, OffPeakPricing, WeekendPricing
from parking_lot import ParkingLot
from ticket import ParkingTicket
import time

# --------------------------
# Create Parking Lot
# --------------------------
parking_lot = ParkingLot()

# --------------------------
# Example Vehicle Entry
# --------------------------
vehicle1 = Car("CAR123")
pricing1 = PeakPricing()
monthly_pass = False  # change True if monthly pass

if parking_lot.allocate_space():
    ticket1 = ParkingTicket(vehicle1, pricing1, monthly_pass)
    print(f"Vehicle {vehicle1.vehicle_id} entered. Space allocated.")

    time.sleep(2)  # simulate parking duration (seconds)
    ticket1.close_ticket()

    fee = ticket1.calculate_fee()
    parking_lot.release_space()

    print(f"Vehicle {vehicle1.vehicle_id} exited.")
    print("Parking fee: $", fee)
    print("Available spaces:", parking_lot.available_spaces)
else:
    print("Parking Full")

# --------------------------
# Another Example with Monthly Pass
# --------------------------
vehicle2 = Bike("BIKE456")
pricing2 = WeekendPricing()
monthly_pass = True

if parking_lot.allocate_space():
    ticket2 = ParkingTicket(vehicle2, pricing2, monthly_pass)
    print(f"\nVehicle {vehicle2.vehicle_id} entered. Space allocated.")

    time.sleep(1)
    ticket2.close_ticket()

    fee = ticket2.calculate_fee()
    parking_lot.release_space()

    print(f"Vehicle {vehicle2.vehicle_id} exited.")
    print("Parking fee: $", fee)
    print("Available spaces:", parking_lot.available_spaces)
else:
    print("Parking Full")
