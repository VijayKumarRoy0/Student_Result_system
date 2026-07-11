import getpass

# Default Admin Credentials
USERNAME = "admin"
PASSWORD = "admin123"


def login():

    print("=" * 50)
    print("      STUDENT RESULT MANAGEMENT SYSTEM")
    print("=" * 50)

    username = input("Username : ")

    password = getpass.getpass("Password : ")

    if username == USERNAME and password == PASSWORD:
        print("\n✅ Login Successful.\n")
        return True

    else:
        print("\n❌ Invalid Username or Password.")
        return False