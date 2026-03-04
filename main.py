from account import Account

def main():
    print("=== Bank Account Management System ===")
    account = Account.load_from_file()

    if account:
        print(f"Loaded existing account for {account.account_holder}")
    else:
        name = input("Enter account holder name: ")
        account = Account(name)

    while True:
        print("\nChoose an option:")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. View Balance")
        print("4. View Transactions")
        print("5. Exit")

        choice = input("Enter choice (1-5): ")

        try:
            if choice == "1":
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)
                print("Deposit successful.")
                account.save_to_file()

            elif choice == "2":
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)
                print("Withdrawal successful.")
                account.save_to_file()

            elif choice == "3":
                print(f"Current Balance: £{account.get_balance():.2f}")

            elif choice == "4":
                transactions = account.get_transactions()
                if not transactions:
                    print("No transactions yet.")
                else:
                    for t in transactions:
                        print(f"{t['timestamp']} - {t['type']} - £{t['amount']:.2f}")

            elif choice == "5":
                print("Exiting System.")
                account.save_to_file()
                break

            else:
                print("Invalid option. Please select 1-5.")

        except ValueError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()