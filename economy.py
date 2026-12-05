class Economy:
    def __init__(self, balance):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.balance = balance

    def add_leaves(self, amount):
        if amount < 0:
            raise ValueError("Amount of leaves to add cannot be negative.")
        self.balance += amount

    def remove_leaves(self, amount):
        if amount < 0:
            raise ValueError("Amount of leaves to remove cannot be negative.")
        if self.balance < amount:
            return False
        self.balance -= amount
        return True

    def can_afford(self, amount):
        if amount < 0:
            raise ValueError("Amount cannot be negative.")
        return self.balance >= amount