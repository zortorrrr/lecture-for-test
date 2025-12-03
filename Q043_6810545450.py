# Name: Kasithat Panya
# Student ID: 6810545450

class BankAccount:
    def __init__(self, owner, balance=0.0):
        self.owner = owner
        self.__balance = float(balance)

    def get_balance(self):
        return f"{self.__balance :.2f}"
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        else:
            return False
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        else:
            return False
    
owner = input("Enter account owner: ")
balance = float(input("Enter initial balance: "))


bank = BankAccount(owner, balance)

print(f"Welcome, {owner}.")

while True:
    com = input("Enter command: ").lower()
    if com == "exit":
        print("Goodbye.")
        break

    elif com.startswith("deposit "):
        try:
            val = float(com.split()[1])
        except (ValueError, IndexError):
            print("Invalid command. Please try again.")
            continue
        if bank.deposit(val):
            print(f"Deposit successful. New balance: {bank.get_balance()}")
        else:
            print("Invalid deposit amount.")

    elif com.startswith("withdraw "):
        try:
            val = float(com.split()[1])
        except (ValueError, IndexError):
            print("Invalid command. Please try again.")
            continue
        if bank.withdraw(val):
            print(f"Withdrawal successful. New balance: {bank.get_balance()}")
        else:
            print("Insufficient funds or invalid amount.")

    elif com.startswith("balance"):
        print(f"Current balance: {bank.get_balance()}")


    

