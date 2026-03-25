# app.py
users = []
expenses = []

################## USER MANAGEMENT #########################
class User:

    @staticmethod
    def add_user():
        try:
            user_id = int(input("Enter user id: "))
            name = input("Enter name: ")

            if not name:
                print("Name cannot be empty")
                return

            for u in users:
                if u["id"] == user_id:
                    print("User already exists")
                    return

            user = {
                "id": user_id,
                "name": name
            }

            users.append(user)
            print("User added successfully")

        except ValueError:
            print("Invalid input! ID must be a number")

    @staticmethod
    def show_users():
        if not users:
            print("No users found")
            return

        for user in users:
            print(f"ID: {user['id']}, Name: {user['name']}")

    @staticmethod
    def delete_user():
        try:
            user_id = int(input("Enter the user id to delete: "))
            for user in users:
                if user["id"] == user_id:
                    users.remove(user)
                    print("User deleted successfully")
                    return
            print("User not found")
        except ValueError:
            print("Invalid input! ID must be a number")


################## EXPENSE MANAGEMENT #########################
def add_expense():
    try:
        user_id = int(input("Enter user id: "))
        amount = float(input("Enter expense amount: "))
        category = input("Enter expense category: ")

        user_exists = any(user["id"] == user_id for user in users)
        if not user_exists:
            print("User not found")
            return

        expense = {
            "user_id": user_id,
            "amount": amount,
            "category": category
        }

        expenses.append(expense)
        print("Expense added successfully")

    except ValueError:
        print("Invalid input! ID must be a number and amount must be valid")


def show_expenses():
    if not expenses:
        print("No expenses found")
        return

    for expense in expenses:
        print(f"User ID: {expense['user_id']}, Amount: {expense['amount']}, Category: {expense['category']}")


def total_expenses():
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total expenses: {total}")