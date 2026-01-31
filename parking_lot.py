class ParkingLot:
    def __init__(self, total_spaces=300):
        self.total_spaces = total_spaces
        self.available_spaces = total_spaces

    def allocate_space(self):
        if self.available_spaces > 0:
            self.available_spaces -= 1
            return True
        return False

    def release_space(self):
        if self.available_spaces < self.total_spaces:
            self.available_spaces += 1
