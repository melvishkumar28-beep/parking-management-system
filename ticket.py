from datetime import datetime

class ParkingTicket:
    def __init__(self, vehicle, pricing_strategy, monthly_pass=False):
        self.vehicle = vehicle
        self.pricing_strategy = pricing_strategy
        self.entry_time = datetime.now()
        self.exit_time = None
        self.monthly_pass = monthly_pass

    def close_ticket(self):
        self.exit_time = datetime.now()

    def calculate_fee(self):
        if self.monthly_pass:
            return 0  # free for monthly pass holders

        duration = self.exit_time - self.entry_time
        hours = max(1, int(duration.total_seconds() / 3600))  # round up 1 hour minimum
        rate = self.vehicle.get_rate()
        return self.pricing_strategy.calculate_fee(hours, rate)
