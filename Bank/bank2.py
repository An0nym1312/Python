from konto import Konto


def main():
    bank = Konto()

    while True:
        print("\n===== BANK MENU =====")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            account_number = input("Enter account number: ")

            try:
                initial_balance = float(input("Enter initial balance: "))
                bank.create_account(account_number, initial_balance)

                print(f"Account {account_number} created successfully.")

            except ValueError as e:
                print(e)

        elif choice == '2':
            account_number = input("Enter account number: ")

            try:
                amount = float(input("Enter deposit amount: "))
                bank.deposit(account_number, amount)

                print(f"Deposited {amount} to account {account_number}.")

            except ValueError as e:
                print(e)

        elif choice == '3':
            account_number = input("Enter account number: ")

            try:
                amount = float(input("Enter withdrawal amount: "))
                bank.withdraw(account_number, amount)

                print(f"Withdrew {amount} from account {account_number}.")

            except ValueError as e:
                print(e)

        elif choice == '4':
            account_number = input("Enter account number: ")

            try:
                balance = bank.get_balance(account_number)
                print(f"Balance for account {account_number}: {balance}")

            except ValueError as e:
                print(e)

        elif choice == '5':
            print("Exiting the program.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()


