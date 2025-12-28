#  # e-commerce using file handling and match case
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
            if username in user_dict:
                print("Username already exists!")
                return

    # Add new user with empty cart
    new_user = {username: {"password": password, "cart": []}}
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
            if username in user_dict:
                if user_dict[username]["password"] == password:
                    print("Login Successful!")
                    user_menu(username)
                    return
                else:
                    print("Incorrect password!")
                    return

    print("Username not found!")


# -------------- USER E-COMMERCE MENU ----------------
def user_menu(username):

    while True:
        print("\n=== E-COMMERCE MENU ===")
        print("1. Add product to cart")
        print("2. View cart")
        print("3. Remove product from cart")
        print("4. Logout")

        choice = input("Enter your choice: ")

        # Read file
        file = open(FILE, "r")
        content = file.read()
        file.close()

        list_users = content.split("-")
        users_data = []

        # Convert JSONs to list
        for i in list_users:
            if i != "":
                users_data.append(json.loads(i))

        # Find current user
        for data in users_data:
            if username in data:
                current = data
                break

        # ---- E-COMMERCE ACTIONS ----

        # ADD TO CART
        if choice == "1":
            product = input("Enter product name: ")
            current[username]["cart"].append(product)
            print("Product added!")

        # VIEW CART
        elif choice == "2":
            cart = current[username]["cart"]
            if len(cart) == 0:
                print("Your cart is empty.")
            else:
                print("\n--- Your Cart ---")
                for i, item in enumerate(cart, start=1):
                    print(f"{i}. {item}")

        # REMOVE FROM CART
        elif choice == "3":
            cart = current[username]["cart"]
            if len(cart) == 0:
                print("Cart empty!")
            else:
                for i, item in enumerate(cart, start=1):
                    print(f"{i}. {item}")

                idx = int(input("Enter item number to remove: "))
                if 1 <= idx <= len(cart):
                    removed = cart.pop(idx - 1)
                    print(f"Removed: {removed}")
                else:
                    print("Invalid index!")

        # LOGOUT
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
