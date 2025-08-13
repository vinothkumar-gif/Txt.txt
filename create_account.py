from First_Module import register

if __name__ == "__main__":
    username = input("Enter username: ")
    email=input("enter the e-mail:")
    password = input("Enter password: ")
    phone = input("Enter phone number: ")

    register(username, email,password, phone)