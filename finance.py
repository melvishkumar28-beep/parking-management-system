# ==========================
# Step 4: Finance Module
# ==========================

class Finance:
    def __init__(self):
        self.__revenue = 0
        self.__expenses = []
        self.__debtors = {}
        self.__creditors = {}

    def add_revenue(self, amount):
        self.__revenue += amount

    def add_expense(self, amount):
        self.__expenses.append(amount)

    def total_expenses(self):
        return sum(self.__expenses)

    def total_revenue(self):
        return self.__revenue

    def profit(self):
        return self.__revenue - self.total_expenses()

    def add_debtor(self, name, amount, days_old):
        self.__debtors[name] = {"amount": amount, "days_old": days_old}

    def add_creditor(self, name, amount):
        self.__creditors[name] = amount

    def get_30_day_debtors(self):
        return [name for name, info in self.__debtors.items() if info["days_old"] >= 30]

    def show_creditors(self):
        for name, amount in self.__creditors.items():
            print(name, ":", amount)
