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
    print("1 - PlaceHolder")
    print("2 - PlaceHolder")
    print("3 - PlaceHolder")
    print("4 - PlaceHolder")
    print("5 - PlaceHolder")
    print("6 - PlaceHolder")
    print("7 - PlaceHolder")
    print("8 - Exit")
    print("-" * 90)

    choice = input("Please enter a option (1-8): ")

    if choice == "8":
        print("Thank you for using!")
        break
    else:
        print("You selected option:", choice)
