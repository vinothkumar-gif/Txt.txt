from connect_mysql import get_connection

def insert_user(name, email, age):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        query = "INSERT INTO users (name, email, age) VALUES (%s, %s, %s)"
        cursor.execute(query, (name, email, age))
        conn.commit()
        print("✅ User inserted successfully!")
    except Exception as e:
        print("❌ Failed to insert:", e)
    finally:
        conn.close()

# ---- MAIN PROGRAM ----
if __name__ == "__main__":
    print("🔄 Enter new user details:")
    name = input("Name: ")
    email = input("Email: ")
    age = input("Age: ")

    try:
        age = int(age)
        insert_user(name, email, age)
    except ValueError:
        print("❌ Age must be a number.")