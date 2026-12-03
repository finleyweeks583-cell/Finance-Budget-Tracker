import time
import pyfiglet


current_bal = 0
total_expenses = 340.50

welcome_text = pyfiglet.figlet_format("Welcome!", font="slant")

for line in welcome_text.splitlines():
    print(line.center(90))
print("-" * 90)
print()
print("PERSONAL FINANCE & BUDGET TRACKER".center(90))
print()
print("-" * 90)

balance_text = f"£{current_bal:.2f}"
expenses_text = f"£{total_expenses:.2f}"

print(f"{'CURRENT BALANCE':<25} {balance_text:<10}".center(90))
print(f"{'TOTAL EXPENSES':<25} {expenses_text:<10}".center(90))

while True:
    print("MAIN MENU".center(90))
    print("-" * 90)
    print("1 - Add transaction")
    print("2 - View transactions")
    print("3 - Edit a transaction")
    print("4 - Delete a transaction")
    print("5 - View reports and statistics")
    print("6 - Manage budgets")
    print("7 - Settings")
    print("8 - Exit")
    print("-" * 90)

    try:
        choice = int(input("Please enter an option (1-8): "))

    except ValueError:
        print("Please enter a valid number!")
        continue

    if choice >= 1 and choice <= 8:
        print("Placeholder")
    else:
        print("That is not a valid option!")
        continue

    if choice == 8:
        print("Thank you for using!")
        break
    elif choice == 1:
        print("What type of transaction would you like to add?")
        print()
        time.sleep(0.50)
        print("1 - An income")
        print("2 - An Expense")
        print()
        while True:
            try:
                transaction_type_input = int(
                    input("Enter an option here (1-2): "))

            except ValueError:
                print("Please enter a valid number!")
                continue

            if transaction_type_input == 1 or transaction_type_input == 2:
                break
            else:
                print("That is not a valid option!")
                continue
        if transaction_type_input == 1:
            transaction_type = "Income"
        elif transaction_type_input == 2:
            transaction_type = "Expense"

        while True:
            try:
                transaction_amount = float(
                    input("How much money is the transaction? £"))
            except ValueError:
                print("Please enter a number amount!")
                continue

            if transaction_amount > 0.00:
                print("Is this the correct ammount?")
                time.sleep(0.50)
                print("1 - Yes")
                print("2 - No")
                print()

                try:
                    transaction_valid = int(input("Chose your option: "))
                    if transaction_valid == 1:
                        print("Place Holder")
                        break
                    else:
                        continue
                except ValueError:
                    print("Please enter a valid number!")
                    continue
            else:
                print("The ammount must be greater  than zero!")
                continue

        if transaction_type == "Income":        
            print("TRANSACTION CATEGORIES".center(90))
            print("-" * 90)
            print("1 - SALARY (WEEKLY)")
            print("2 - SALARY (MONTHLY)")
            print("3 - BUSINESS")
            print("3 - GIFT")
            print("4 - OTHER")
            print("-" * 90)

        elif transaction_type == "Expense":
            print("TRANSACTION CATEGORIES".center(90))
            print("-" * 90)
            print("PLACEHOLDER")
            print("-" * 90)
            
    else:
        print("You selected option:", choice)
