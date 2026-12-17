class Konto:
    def __init__(self):
        self.accounts = {}

    def create_account(self, account_number, initial_balance=0):
        if account_number in self.accounts:
            raise ValueError("Account already exists.")

        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self.accounts[account_number] = initial_balance

    def deposit(self, account_number, amount):
        if account_number not in self.accounts:
            raise ValueError("Account does not exist.")

        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.accounts[account_number] += amount

    def withdraw(self, account_number, amount):
        if account_number not in self.accounts:
            raise ValueError("Account does not exist.")

        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if self.accounts[account_number] < amount:
            raise ValueError("Insufficient funds.")

        self.accounts[account_number] -= amount

    def get_balance(self, account_number):
        if account_number not in self.accounts:
            raise ValueError("Account does not exist.")

        return self.accounts[account_number]

    