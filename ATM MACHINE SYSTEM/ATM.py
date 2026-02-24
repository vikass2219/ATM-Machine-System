import os
from datetime import datetime

ACC_FILE = "accounts.txt"
TRANS_FILE = "transactions.txt"


class Bank:
    def __init__(self, name, acc_no, acc_type, pin, balance):
        self.name = name
        self.acc_no = acc_no
        self.acc_type = acc_type
        self.pin = pin
        self.balance = balance

    def to_line(self):
        return f"{self.name},{self.acc_no},{self.acc_type},{self.pin},{self.balance}\n"


def load_accounts():
    accounts = {}
    if os.path.exists(ACC_FILE):
        with open(ACC_FILE, "r") as f:
            for line in f:
                name, acc, acc_type, pin, bal = line.strip().split(",")
                accounts[acc] = Bank(name, acc, acc_type, pin, int(bal))
    return accounts


def save_accounts(accounts):
    with open(ACC_FILE, "w") as f:
        for acc in accounts.values():
            f.write(acc.to_line())


def log_transaction(acc_no, action, amount, balance):
    time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    with open(TRANS_FILE, "a") as f:
        f.write(f"{time},{acc_no},{action},{amount},{balance}\n")


def create_account(accounts):
    name = input("Enter Name: ")
    acc_no = input("Enter Account Number: ")
    acc_type = input("Enter Account Type: ")
    pin = input("Set 4-digit PIN: ")
    balance = int(input("Enter Initial Balance: "))

    accounts[acc_no] = Bank(name, acc_no, acc_type, pin, balance)
    save_accounts(accounts)
    print("✅ Account Created Successfully")


def login(accounts):
    acc_no = input("Enter Account Number: ")
    pin = input("Enter PIN: ")

    if acc_no in accounts and accounts[acc_no].pin == pin:
        print(f"\nWelcome {accounts[acc_no].name} 👋")
        return accounts[acc_no]
    else:
        print("❌ Invalid Account or PIN")
        return None


def change_pin(account, accounts):
    old = input("Enter Old PIN: ")
    if old == account.pin:
        new = input("Enter New PIN: ")
        account.pin = new
        save_accounts(accounts)
        print("✅ PIN Changed Successfully")
    else:
        print("❌ Wrong Old PIN")


def show_transactions(acc_no):
    if not os.path.exists(TRANS_FILE):
        print("No transactions found")
        return

    print("\n📜 Transaction History:")
    with open(TRANS_FILE, "r") as f:
        found = False
        for line in f:
            date, acc, action, amt, bal = line.strip().split(",")
            if acc == acc_no:
                print(f"{date} | {action} | ₹{amt} | Balance ₹{bal}")
                found = True
        if not found:
            print("No transactions for this account")


def atm_menu(account, accounts):
    while True:
        print("\n1. Balance Enquiry")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Transaction History")
        print("6. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            print("💰 Balance:", account.balance)

        elif choice == "2":
            amt = int(input("Enter deposit amount: "))
            account.balance += amt
            save_accounts(accounts)
            log_transaction(account.acc_no, "Deposit", amt, account.balance)
            print("✅ Amount Deposited")

        elif choice == "3":
            amt = int(input("Enter withdraw amount: "))
            if amt <= account.balance:
                account.balance -= amt
                save_accounts(accounts)
                log_transaction(account.acc_no, "Withdraw", amt, account.balance)
                print("✅ Withdrawal Successful")
            else:
                print("❌ Insufficient Balance")

        elif choice == "4":
            change_pin(account, accounts)

        elif choice == "5":
            show_transactions(account.acc_no)

        elif choice == "6":
            print("🔒 Logged Out")
            break

        else:
            print("Invalid choice")


def main():
    accounts = load_accounts()

    while True:
        print("\n====== ATM SYSTEM ======")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            create_account(accounts)

        elif choice == "2":
            user = login(accounts)
            if user:
                atm_menu(user, accounts)

        elif choice == "3":
            print("Thank you for using ATM 🙏")
            break

        else:
            print("Invalid option")


main()