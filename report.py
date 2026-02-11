# ==========================
# Step 5: Report Module
# ==========================

class Report:
    def __init__(self):
        self.sales = {"weekly_pass": 0, "monthly_pass": 0, "single_entry_pass": 0}
        self.monthly_cars = {}

    def record_pass_sale(self, pass_type):
        if pass_type in self.sales:
            self.sales[pass_type] += 1

    def record_car_entry(self, month):
        self.monthly_cars[month] = self.monthly_cars.get(month, 0) + 1

    def generate_sales_report(self):
        print("Monthly Sales Report")
        for key, value in self.sales.items():
            print(key, ":", value)

    def generate_car_report(self):
        print("Cars Per Month")
        for month, count in self.monthly_cars.items():
            print(month, ":", count)
