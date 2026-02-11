# ==========================
# Step 6: Main Menu Integration
# ==========================
from vehicle import Car, Bike, Truck
from parking_ticket import ParkingTicket
from parking_lot import ParkingLot
from finance import Finance
from report import Report

def main():
    parking_lot = ParkingLot()
    finance = Finance()
    report = Report()

    while True:
        print("\n1. Enter Vehicle")
        print("2. Exit Vehicle")
        print("3. Add Expense")
        print("4. Add Debtor")
        print("5. Add Creditor")
        print("6. Generate Report")
        print("7. Show Financial Summary")
        print("8. Exit")

        choice = input("Select option: ")

        try:
            if choice == "1":
                vehicle_type = input("Vehicle type (car/bike/truck): ").lower()
                plate = input("Plate number: ")
                vehicle_class = {"car": Car, "bike": Bike, "truck": Truck}.get(vehicle_type)
                if not vehicle_class:
                    print("Invalid type")
                    continue
                ticket = ParkingTicket(vehicle_class(plate))
                parking_lot.allocate_space(ticket)

            elif choice == "2":
                if not parking_lot.active_tickets:
                    print("No vehicles parked.")
                    continue
                ticket = parking_lot.active_tickets[0]
                ticket.close_ticket()
                fee = ticket.calculate_fee()
                print("Fee:", fee)
                finance.add_revenue(fee)
                parking_lot.release_space(ticket)

            elif choice == "3":
                finance.add_expense(float(input("Expense amount: ")))

            elif choice == "4":
                name = input("Debtor name: ")
                amount = float(input("Amount: "))
                days = int(input("Days old: "))
                finance.add_debtor(name, amount, days)

            elif choice == "5":
                name = input("Creditor name: ")
                amount = float(input("Amount: "))
                finance.add_creditor(name, amount)

            elif choice == "6":
                report.generate_sales_report()
                report.generate_car_report()
                print("30-Day Debtors:", finance.get_30_day_debtors())

            elif choice == "7":
                print("Total Revenue:", finance.total_revenue())
                print("Total Expenses:", finance.total_expenses())
                print("Profit:", finance.profit())
                finance.show_creditors()

            elif choice == "8":
                break

            else:
                print("Invalid option.")

        except ValueError:
            print("Invalid input type.")


if __name__ == "__main__":
    main()
