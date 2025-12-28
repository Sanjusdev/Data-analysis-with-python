import json

FILE = "credentials.txt"


# ---------------- REGISTER -----------------
def register():
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    open(FILE, "a").close()  # Create file if not exists

    file = open(FILE, "r")
    content = file.read()
    file.close()

    list_users = content.split("-")

    # Check if username exists
    for i in list_users:
        if i != "":
            user_dict = json.loads(i)
            if user_dict["username"] == username:
                print("Username already exists!")
                return

    # Add new user
    new_user = {"username": username, "password": password, "balance": 0}
    json_user = json.dumps(new_user)

    file = open(FILE, "a")
    file.write(json_user + "-")
    file.close()

    print("Registration Successful!")


# ---------------- LOGIN -----------------
def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    file = open(FILE, "r")
    content = file.read()
    file.close()

    list_users = content.split("-")

    for i in list_users:
        if i != "":
            user_dict = json.loads(i)
            if user_dict["username"] == username:
                if user_dict["password"] == password:
                    print("Login Successful!")
                    user_menu(username)
                    return
                else:
                    print("Incorrect password!")
                    return

    print("Username not found!")


# -------------- USER ACCOUNT MENU ----------------
def user_menu(username):

    while True:
        print("\n=== ACCOUNT MENU ===")
        print("1. Check Balance")
        print("2. Add Balance")
        print("3. Withdraw Balance")
        print("4. Logout")

        choice = input("Enter your choice: ")

        # Read file every time
        file = open(FILE, "r")
        content = file.read()
        file.close()

        list_users = content.split("-")

        # Convert all JSON objects into list
        users_data = []
        for i in list_users:
            if i != "":
                users_data.append(json.loads(i))

        # Find current user dict
        for data in users_data:
            if data["username"] == username:
                current = data
                break

        # ---- ACCOUNT ACTIONS ----
        if choice == "1":
            print("Your balance:", current["balance"])

        elif choice == "2":
            amt = int(input("Enter amount to add: "))
            current["balance"] += amt
            print("Amount added!")

        elif choice == "3":
            amt = int(input("Enter amount to withdraw: "))
            if amt > current["balance"]:
                print("Insufficient balance!")
            else:
                current["balance"] -= amt
                print("Withdrawal successful!")

        elif choice == "4":
            print("Logging out...")
            break

        else:
            print("Invalid choice!")
            continue

        # ---- SAVE CHANGES BACK TO FILE ----
        file = open(FILE, "w")
        for user in users_data:
            file.write(json.dumps(user) + "-")
        file.close()


# ---------------- MAIN MENU -----------------
while True:
    print("\n1. Register")
    print("2. Login")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            register()
        case 2:
            login()
        case 3:
            print("Exiting...")
            break
        case _:
            print("Invalid choice! Try again.")