class Economy:
    # Initializes the economy with a non-negative starting balance.
    def __init__(self, balance):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.balance = balance

    # Adds leaves to the player's balance.
    def add_leaves(self, amount):
        if amount < 0:
            raise ValueError("Amount of leaves to add cannot be negative.")
        self.balance += amount

    # Attempts to deduct leaves, returning True if successful
    # or False if the player cannot afford the amount.
    def remove_leaves(self, amount):
        if amount < 0:
            raise ValueError("Amount of leaves to remove cannot be negative.")
        if self.balance < amount:
            return False
        self.balance -= amount
        return True

    # Checks whether the player has enough leaves for a purchase.
    def can_afford(self, amount):
        if amount < 0:
            raise ValueError("Amount cannot be negative.")
        return self.balance >= amount
