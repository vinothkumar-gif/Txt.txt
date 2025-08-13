import mysql.connector
from mysql.connector import Error

def create_connection():
    """
    Establishes and returns a connection to the irctc_db MySQL database.
    """
    try:
        connection = mysql.connector.connect(
            host='localhost',        # Change if your DB is hosted remotely
            user='root',    # Replace with your MySQL username
            password='Aspire@123',# Replace with your MySQL password
            database='irctc_db'      # Target database
        )

    except Error as e:
        print(f"rror while connecting to MySQL: {e}")
        return None