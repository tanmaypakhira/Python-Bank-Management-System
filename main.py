
import json
import secrets
import string
from pathlib import Path


class Bank:

    DATABASE = Path(__file__).parent / "data.json"
    data = []

    # Load existing account data
    @classmethod
    def load_data(cls):
        try:
            if cls.DATABASE.exists():
                cls.data = json.loads(cls.DATABASE.read_text())

                if not isinstance(cls.data, list):
                    raise ValueError("Invalid database format.")

            else:
                cls.DATABASE.write_text("[]")
                cls.data = []

        except (json.JSONDecodeError, ValueError, OSError) as err:
            print(f"Database error: {err}")
            cls.data = []

    # Save account data
    @classmethod
    def update_data(cls):
        temp_file = cls.DATABASE.with_suffix(".tmp")

        temp_file.write_text(
            json.dumps(cls.data, indent=4)
        )

        temp_file.replace(cls.DATABASE)

    # Generate unique account number
    @classmethod
    def generate_account_number(cls):
        while True:
            account_number = ''.join(
                secrets.choice(string.digits)
                for _ in range(8)
            )

            if not any(
                user["accountNumber"] == account_number
                for user in cls.data
            ):
                return account_number

    # Find and authenticate user
    @classmethod
    def authenticate(cls):
        acc_num = input("Enter account number: ").strip()
        pin = input("Enter your 4-digit PIN: ").strip()

        for user in cls.data:
            if (
                user["accountNumber"] == acc_num
                and user["pin"] == pin
            ):
                return user

        print("Invalid account number or PIN.")
        return None

    # Create new account
    def create_account(self):

        name = input("Enter your name: ").strip()

        try:
            age = int(input("Enter your age: "))
        except ValueError:
            print("Age must be a valid number.")
            return

        mobile = input("Enter your mobile number: ").strip()
        pin = input("Create a 4-digit PIN: ").strip()

        if not name:
            print("Name cannot be empty.")
            return

        if age < 18:
            print("Sorry! You are not eligible.")
            return

        if not mobile.isdigit() or len(mobile) != 10:
            print("Mobile number must contain 10 digits.")
            return

        if not pin.isdigit() or len(pin) != 4:
            print("PIN must contain exactly 4 digits.")
            return

        account = {
            "name": name,
            "age": age,
            "mobile number": mobile,
            "pin": pin,
            "accountNumber": self.generate_account_number(),
            "balance": 0
        }

        self.data.append(account)
        self.update_data()

        print("\nAccount created successfully!")
        print(f"Account Number: {account['accountNumber']}")
        print(f"Account Holder: {name}")

    # Deposit money
    def deposit_money(self):

        user = self.authenticate()

        if not user:
            return

        try:
            amount = int(input("Enter deposit amount: "))
        except ValueError:
            print("Please enter a valid amount.")
            return

        if amount <= 0 or amount > 50000:
            print("Deposit must be between 1 and 50000.")
            return

        user["balance"] += amount
        self.update_data()

        print(f"Successfully deposited Rs. {amount}")
        print(f"Available balance: Rs. {user['balance']}")

    # Withdraw money
    def withdraw_money(self):

        user = self.authenticate()

        if not user:
            return

        try:
            amount = int(input("Enter withdrawal amount: "))
        except ValueError:
            print("Please enter a valid amount.")
            return

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        if amount > user["balance"]:
            print("Insufficient balance.")
            return

        user["balance"] -= amount
        self.update_data()

        print(f"Successfully withdrawn Rs. {amount}")
        print(f"Available balance: Rs. {user['balance']}")

    # Show account details
    def show_details(self):

        user = self.authenticate()

        if not user:
            return

        print("\n------ ACCOUNT DETAILS ------")

        for key, value in user.items():

            if key == "pin":
                continue

            print(f"{key}: {value}")

    # Update account details
    def update_details(self):

        user = self.authenticate()

        if not user:
            return

        print("\nEnter new details or press Enter to skip.")

        name = input("New name: ").strip()
        mobile = input("New mobile number: ").strip()
        pin = input("New PIN: ").strip()

        if name:
            user["name"] = name

        if mobile:
            if not mobile.isdigit() or len(mobile) != 10:
                print("Invalid mobile number.")
                return
            user["mobile number"] = mobile

        if pin:
            if not pin.isdigit() or len(pin) != 4:
                print("Invalid PIN.")
                return
            user["pin"] = pin

        self.update_data()
        print("Account details updated successfully!")

    # Delete account
    def delete_account(self):

        user = self.authenticate()

        if not user:
            return

        print(f"\nAccount Holder: {user['name']}")

        confirm = input(
            "Are you sure you want to delete this account? (Y/N): "
        ).strip().lower()

        if confirm == "y":
            self.data.remove(user)
            self.update_data()
            print("Account deleted successfully!")

        elif confirm == "n":
            print("Account deletion cancelled.")

        else:
            print("Invalid choice.")


# Main menu
def main():

    Bank.load_data()
    user = Bank()

    while True:

        print("\n========== BANKING SYSTEM ==========")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Show Account Details")
        print("5. Update Account Details")
        print("6. Delete Account")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            user.create_account()

        elif choice == "2":
            user.deposit_money()

        elif choice == "3":
            user.withdraw_money()

        elif choice == "4":
            user.show_details()

        elif choice == "5":
            user.update_details()

        elif choice == "6":
            user.delete_account()

        elif choice == "7":
            print("Thank you for using our banking system!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
