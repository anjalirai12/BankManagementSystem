# Bank Management System using OOP

class Account:
    """Base class for all account types"""
    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ₹{amount}. New balance: ₹{self.balance}")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn ₹{amount}. Remaining balance: ₹{self.balance}")
        else:
            print("Insufficient balance or invalid amount.")

    def get_balance(self):
        print(f"Account Balance: ₹{self.balance}")

    def __str__(self):
        return f"Account({self.acc_no}) - {self.name} | Balance: ₹{self.balance}"



# Derived Classes


class SavingsAccount(Account):
    """Savings account with interest feature"""
    def __init__(self, acc_no, name, balance=0, interest_rate=0.05):
        super().__init__(acc_no, name, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Interest ₹{interest} added. New balance: ₹{self.balance}")


class CurrentAccount(Account):
    """Current account with overdraft facility"""
    def __init__(self, acc_no, name, balance=0, overdraft_limit=5000):
        super().__init__(acc_no, name, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if 0 < amount <= self.balance + self.overdraft_limit:
            self.balance -= amount
            print(f"Withdrawn ₹{amount}. Remaining balance: ₹{self.balance}")
        else:
            print("Overdraft limit exceeded or invalid amount.")



# Bank Class (Manages Accounts)


class Bank:
    def __init__(self):
        self.accounts = {}

    def add_account(self, account):
        if account.acc_no in self.accounts:
            print("Account number already exists!")
        else:
            self.accounts[account.acc_no] = account
            print(f"Account for {account.name} created successfully.")

    def get_account(self, acc_no):
        return self.accounts.get(acc_no)

    def delete_account(self, acc_no):
        if acc_no in self.accounts:
            del self.accounts[acc_no]
            print(f"Account {acc_no} deleted successfully.")
        else:
            print("Account not found.")

    def list_accounts(self):
        if not self.accounts:
            print("No accounts available.")
        else:
            print("\n--- All Bank Accounts ---")
            for acc in self.accounts.values():
                print(acc)
            print("--------------------------")



# CLI Menu


def main():
    bank = Bank()

    while True:
        print("\n=== BANK MANAGEMENT SYSTEM ===")
        print("1. Create Savings Account")
        print("2. Create Current Account")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Check Balance")
        print("6. Add Interest (Savings only)")
        print("7. List All Accounts")
        print("8. Delete Account")
        print("9. Exit")

        choice = input("Enter choice (1-9): ")

        if choice == "1":
            acc_no = input("Enter account number: ")
            name = input("Enter account holder name: ")
            balance = float(input("Enter initial balance: "))
            acc = SavingsAccount(acc_no, name, balance)
            bank.add_account(acc)

        elif choice == "2":
            acc_no = input("Enter account number: ")
            name = input("Enter account holder name: ")
            balance = float(input("Enter initial balance: "))
            acc = CurrentAccount(acc_no, name, balance)
            bank.add_account(acc)

        elif choice == "3":
            acc_no = input("Enter account number: ")
            acc = bank.get_account(acc_no)
            if acc:
                amount = float(input("Enter amount to deposit: "))
                acc.deposit(amount)
            else:
                print("Account not found.")

        elif choice == "4":
            acc_no = input("Enter account number: ")
            acc = bank.get_account(acc_no)
            if acc:
                amount = float(input("Enter amount to withdraw: "))
                acc.withdraw(amount)
            else:
                print("Account not found.")

        elif choice == "5":
            acc_no = input("Enter account number: ")
            acc = bank.get_account(acc_no)
            if acc:
                acc.get_balance()
            else:
                print("Account not found.")

        elif choice == "6":
            acc_no = input("Enter account number: ")
            acc = bank.get_account(acc_no)
            if isinstance(acc, SavingsAccount):
                acc.add_interest()
            else:
                print("Interest can only be added to Savings Accounts.")

        elif choice == "7":
            bank.list_accounts()

        elif choice == "8":
            acc_no = input("Enter account number to delete: ")
            bank.delete_account(acc_no)

        elif choice == "9":
            print("Exiting... Thank you for banking with us!")
            break

        else:
            print("Invalid choice. Try again.")


# Run the program
if __name__ == "__main__":
    main()
