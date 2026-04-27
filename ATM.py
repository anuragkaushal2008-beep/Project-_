class ATM:
    def __init__(self, balance=0):
        self.balance = balance
        self.transactions = [] 

    def display_balance(self):
        print(f"Current Balance: ₹{self.balance}")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited ₹{amount}")
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrew ₹{amount}")
            print(f"₹{amount} withdrawn successfully.")

    def show_statement(self):
        print("\n--- Transaction Statement ---")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for t in self.transactions:
                print(t)


def main():
    atm = ATM(1000)  

    while True:
        print("\n===== ATM MENU =====")
        print("1. Display Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transaction Statement")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            atm.display_balance()

        elif choice == "2":
            amount = float(input("Enter amount to deposit: ₹"))
            atm.deposit(amount)

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: ₹"))
            atm.withdraw(amount)

        elif choice == "4":
            atm.show_statement()

        elif choice == "5":
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

        