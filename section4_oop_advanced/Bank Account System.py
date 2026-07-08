import re


class Account:
    def __init__(self, acc_number, name, balance):
        if not self.validate_account_number(acc_number):
            raise ValueError("Invalid account number format!")
        self.acc_number = acc_number
        self.name = name
        self.__balance = balance

    def validate_account_number(self, acc_number):
        pattern = r"^[A-Z]{2}[0-9]{6}$"
        return bool(re.match(pattern, acc_number))

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        self.__balance = amount

    def deposit(self, amount):
        if amount <= 0:
            print("\nInvalid deposit amount!\n")
        else:
            self.__balance += amount
            print("\nDeposit successful! New balance:", self.__balance, "\n")

    def withdraw(self, amount):
        if amount <= 0:
            print("\nInvalid withdrawal amount!\n")
        elif amount > self.__balance:
            print("\nInsufficient balance!\n")
        else:
            self.__balance -= amount
            print("\nWithdrawal successful! New balance:", self.__balance, "\n")

    def display(self):
        print("\nAccount Number:", self.acc_number)
        print("Name:", self.name)
        print("Balance:", self.get_balance(), "\n")


class SavingsAccount(Account):
    def __init__(self, acc_number, name, balance):
        super().__init__(acc_number, name, balance)
        self.min_balance = 1000

    def withdraw(self, amount):
        if amount <= 0:
            print("\nInvalid withdrawal amount!\n")
        elif self.get_balance() - amount < self.min_balance:
            print("\nWithdrawal denied! Minimum balance of", self.min_balance, "must be maintained.\n")
        else:
            self.set_balance(self.get_balance() - amount)
            print("\nWithdrawal successful! New balance:", self.get_balance(), "\n")


class CurrentAccount(Account):
    def __init__(self, acc_number, name, balance):
        super().__init__(acc_number, name, balance)
        self.overdraft_limit = 5000

    def withdraw(self, amount):
        if amount <= 0:
            print("\nInvalid withdrawal amount!\n")
        elif self.get_balance() - amount < -self.overdraft_limit:
            print("\nWithdrawal denied! Overdraft limit exceeded.\n")
        else:
            self.set_balance(self.get_balance() - amount)
            print("\nWithdrawal successful! New balance:", self.get_balance(), "\n")


accounts = {}

while True:
    print("---------- BANK ACCOUNT SYSTEM ----------")
    print("1. Create Savings Account")
    print("2. Create Current Account")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. View Account Details")
    print("6. Exit")
    print("--------------------------------------------")

    choice = input("Enter your choice (1-6): ")

    if choice == "1" or choice == "2":
        acc_number = input("Enter Account Number (format: AB123456): ")
        name = input("Enter Account Holder Name: ")
        balance = float(input("Enter Initial Balance: "))

        try:
            if choice == "1":
                accounts[acc_number] = SavingsAccount(acc_number, name, balance)
            else:
                accounts[acc_number] = CurrentAccount(acc_number, name, balance)
            print("\nAccount created successfully!\n")
        except ValueError as e:
            print("\nError:", e, "\n")

    elif choice == "3":
        acc_number = input("Enter Account Number: ")
        if acc_number in accounts:
            amount = float(input("Enter deposit amount: "))
            accounts[acc_number].deposit(amount)
        else:
            print("\nAccount not found!\n")

    elif choice == "4":
        acc_number = input("Enter Account Number: ")
        if acc_number in accounts:
            amount = float(input("Enter withdrawal amount: "))
            accounts[acc_number].withdraw(amount)
        else:
            print("\nAccount not found!\n")

    elif choice == "5":
        acc_number = input("Enter Account Number: ")
        if acc_number in accounts:
            accounts[acc_number].display()
        else:
            print("\nAccount not found!\n")

    elif choice == "6":
        print("\nExiting the system. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please select between 1-6.\n")