# ==========================
# Step 2: ParkingTicket Class
# ==========================
from datetime import datetime

class ParkingTicket:
    def __init__(self, vehicle):
        self.vehicle = vehicle
        self.entry_time = datetime.now()
        self.exit_time = None

    def close_ticket(self):
        self.exit_time = datetime.now()

    def calculate_fee(self):
        if self.exit_time is None:
            return 0
        duration = (self.exit_time - self.entry_time).seconds / 3600
        if duration <= 0:
            duration = 1
        return duration * self.vehicle.get_hourly_rate()
