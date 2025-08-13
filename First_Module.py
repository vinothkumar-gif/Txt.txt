import re
from mysql.connector import Error
from config import create_connection

def is_valid_username(username, cursor):
    cursor.execute("SELECT username FROM users WHERE username = %s", (username,))
    return cursor.fetchone() is None

def is_valid_email(email, cursor):
    # Basic email format check
    if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
        return False
    cursor.execute("SELECT email FROM users WHERE email = %s", (email,))
    return cursor.fetchone() is None

def is_valid_password(password):
    return re.match(r'^[A-Za-z0-9._%+-]+@gmail\.com$', password)
 
def validPassword(password):
    return (
        len(password) >= 8 and
        re.search(r'[A-Za-z]',password ) and
        re.search(r'\d', password) and
        re.search(r'[@#$]', password)
    )

def is_valid_phone(phone, cursor):
    # Must be 10 digits and unique
    if not re.match(r'^\d{10}$', phone):
        return False
    cursor.execute("SELECT phone FROM users WHERE phone = %s", (phone,))
    return cursor.fetchone() is None

def ensureTable():
    connection =  create_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE,
            email VARCHAR(100) UNIQUE,
            password VARCHAR(100),
            phone VARCHAR(15)
        )
        """)
        connection.commit()
    finally:
        cursor.close()
        connection.close()
        
def register(username, email, password, phone):
    if not username or not email or not password or not phone:
        print("Fields cannot be empty")
        return

    connection = create_connection()
    try:
        cursor = connection.cursor()

        if not is_valid_username(username, cursor):
            print("Username already exists")
            return
        if not is_valid_email(email, cursor):
            print("Invalid or already registered email")
            return
        if not validPassword(password):
            print("Weak password")
            return
        if not is_valid_phone(phone, cursor):
            print("Invalid or already registered phone number")
            return

        cursor.execute(
            "INSERT INTO users (username, email, password, phone) VALUES (%s, %s, %s, %s)",
            (username, email, password, phone)
        )
        connection.commit()
        print("Registered successfully")
    except Exception as error:
        connection.rollback()
        print("Registration failed:", str(error))
    finally:
        cursor.close()
        connection.close()
 
def login():
    email = input("Email: ").strip()
    password = input("Password: ").strip()
    connection =  create_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id, username FROM users WHERE email=%s AND password=%s", (email, password))
        user = cursor.fetchone()
        if user:
            print(f"Welcome, {user[1]}")
            return user[0]  # return user_id
        else:
            print("Invalid credentials")
            return None
    finally:
        cursor.close()
        connection.close()
 
def updateProfile(user_id):
    new_phone_number = input("New phone: ").strip()
    if not is_valid_phone(new_phone_number):
        print("Invalid phone")
        return
    connection =  create_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("UPDATE users SET phone=%s WHERE id=%s", (new_phone_number, user_id))
        connection.commit()
        print("Profile updated")
    finally:
        cursor.close()
        connection.close()
 
def deleteAccount(user_id):
    confirm = input("Type DELETE to confirm account deletion: ")
    if confirm != "DELETE":
        print("Cancelled")
        return
    connection =  create_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM users WHERE id=%s", (user_id,))
        connection.commit()
        print("Account deleted")
    finally:
        cursor.close()
        connection.close()
 
def main():
    ensureTable()
    while True:
        print("\n1.Register  2.Login  3.Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            register()
        elif choice == "2":
            user_id = login()
            if user_id:
                while True:
                    print("\n1.Update Profile  2.Delete Account  3.Logout")
                    choice = input("Choose: ").strip()
                    if choice == "1":
                        updateProfile(user_id)
                    elif choice == "2":
                        deleteAccount(user_id)
                        break
                    elif choice == "3":
                        break
                    else:
                        print("Invalid")
        elif choice == "3":
            print("Goodbye")
            break
        else:
            print("Invalid")
 
if __name__ == "__main__":
    main()
        
        



