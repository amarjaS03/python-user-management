# main.py
from app import User, add_expense, show_expenses, total_expenses

while True:
    print("\n--- MENU ---")
    print("1. Add User")
    print("2. Show Users")
    print("3. Delete User")
    print("4. Add Expense")
    print("5. Show Expenses")
    print("6. Total Expense")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        User.add_user()
    elif choice == "2":
        User.show_users()
    elif choice == "3":
        User.delete_user()
    elif choice == "4":
        add_expense()
    elif choice == "5":
        show_expenses()
    elif choice == "6":
        total_expenses()
    elif choice == "7":
        print("Exiting...")
        break
    else:
        print("Invalid choice")