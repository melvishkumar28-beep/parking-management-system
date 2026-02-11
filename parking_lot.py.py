# ==========================
# Step 3: ParkingLot Class
# ==========================

class ParkingLot:
    def __init__(self, total_spaces=300):
        self.total_spaces = total_spaces
        self.available_spaces = total_spaces
        self.active_tickets = []

    def allocate_space(self, ticket):
        if self.available_spaces > 0:
            self.active_tickets.append(ticket)
            self.available_spaces -= 1
            print("Space allocated.")
        else:
            print("Parking full.")

    def release_space(self, ticket):
        if ticket in self.active_tickets:
            self.active_tickets.remove(ticket)
            self.available_spaces += 1
            print("Space released.")
