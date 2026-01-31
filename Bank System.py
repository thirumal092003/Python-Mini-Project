# Bank Management System using Python OOP
class Account:
    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.__balance = balance   # private variable (encapsulation)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.__balance


class SavingsAccount(Account):
    def __init__(self, acc_no, name, balance, interest_rate):
        super().__init__(acc_no, name, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate / 100
        self.deposit(interest)
        print("Interest added")


# Menu-driven program
acc = SavingsAccount(101, "Thiru", 5000, 5)

while True:
    print("\n--- Bank Menu ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Add Interest")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        amt = float(input("Enter amount: "))
        acc.deposit(amt)

    elif choice == 2:
        amt = float(input("Enter amount: "))
        acc.withdraw(amt)

    elif choice == 3:
        print("Balance:", acc.get_balance())

    elif choice == 4:
        acc.add_interest()

    elif choice == 5:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
