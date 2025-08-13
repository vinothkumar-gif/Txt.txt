from V_IRCTC import login_user
from Train_details import train_search_main

def main():
    print("=== Welcome to IRCTC ===")
    logged_in = False

    while not logged_in:
        print("\n1. Login")
        print("2. Register (if new user)")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            logged_in = login_user()
        elif choice == '2':
            from user import register_user  # import here to avoid circular imports
            register_user()
        elif choice == '3':
            print("Goodbye!")
            return
        else:
            print("Invalid choice.")

    # If login successful, launch train search module
    train_search_main()

if __name__ == "__main__":
    main()
