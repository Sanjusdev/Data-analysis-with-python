# # calculator using function and try except
# num1 = int(input("Enter the first number: "))
# num2 = int(input("Enter the second number: "))
 
# def add(a, b):
#     return a + b
# def subtract(a, b):
#     return a - b
# def multiply(a, b):
#     return a * b
# def divide(a, b):
#     try:
#      return a / b
#     except ZeroDivisionError:
#      print("Error: Division by zero is not allowed.")
# operation = input("Enter operation (+, -, *, /): ")
# if operation == '+':
#     result = add(num1, num2)
#     print("The result is:", result)
# elif operation == '-':
#     result = subtract(num1, num2)
#     print("The result is:", result)
# elif operation == '*':
#     result = multiply(num1, num2)
#     print("The result is:", result)
# elif operation == '/':
#     result = divide(num1, num2)
#     print("The result is:", result)



# # multiplication table
# try:
#     num = int(input("Enter a number: "))
#     for i in range(1, 11):
#         print(f"{num} x {i} = {num*i}")
# except ValueError:
#     print("Error: Please enter a valid number.")


# # print even or odd
# try:
#     num = int(input("Enter a number: "))
#     if num % 2 == 0:
#         print("The number is even")
#     else:
#         print("The number is odd")
# except ValueError:
#     print("Error: Please enter a valid integer.")


# # check palindrome
# try:
#     n = input("Enter a number: ")
#     int_n = int(n)      # convert to int to check numeric validity
#     if n == n[::-1]:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
# except ValueError:
#     print("Error: Please enter digits only.")




# login without registration with function
# def login():
#     try:
#         username = input("Username: ")
#         password = input("Password: ")

#         if username == "admin" and password == "1234":
#             print("Login Successful")
#         else:
#             print("Login Failed")

#     except Exception as e:
#         print("An error occurred:", e)


# # call the function
# login()


# login and registration system with list of dictionaries
# usernames = []

# def register():
#     try:
#         username = input("Create username: ")

#         # check if username already exists
#         for user in usernames:
#             if username in user:
#                 print("Username already exists! Try another.\n")
#                 return   # stop registration

#         password = input("Create password: ")
#         dict_store = {username: password}
#         usernames.append(dict_store)

#         print("Registration Successful!\n")
#         print(usernames)

#     except Exception as e:
#         print("Error during registration:", e)


# def login():
#     try:
#         username = input("Enter username: ")
#         password = input("Enter password: ")

#         for user in usernames:
#             if username in user and user[username] == password:
#                 print("Login Successful!")
#                 return

#         print("Login Failed!")

#     except Exception as e:
#         print("Error during login:", e)


# while True:
#     try:
#         choice = int(input("Enter 1 to register, 2 to login, 3 to exit: "))

#         match choice:
#             case 1:
#                 register()
#             case 2:
#                 login()
#             case 3:
#                 print("Exiting the program.")
#                 break
#             case _:
#                 print("Invalid choice. Try again.")

#     except ValueError:
#         print("Invalid input! Please enter a number (1, 2, or 3).")

#     except Exception as e:
#         print("Unexpected error:", e)


# search name in list using while loop
try:
    list=["sanju","ritika","sarah"]
    name=input("enter the name to be searched:")
    while True:
        if name in list:
            print("name found in the list")
            break
        else:
            print("name not found in the list")
            break
except Exception as e:
    print("Error:", e)


# search name in dictionary using while loop
try:
    dict={"sanju":2121,"ritika":2020,"sarah":2222}
    dict1=dict.keys()
    name=(input("enter the name :"))
    while True:
        if name in dict1:
            print("name found in the dictionary")
            break
        else:
            print("name not found in the dictionary")
            break
except Exception as e:
    print("Error:", e)


# update or add user in dictionary using while loop
try:
    dict = {
        "user1": "pass123",
        "user2": "hello456"
    }

    username = input("Enter username: ")
    password = input("Enter password: ")

    keys = list(dict.keys())
    i = 0

    while i < len(keys):
        if username == keys[i]:
            dict[username] = password
            print(f"Password for '{username}' updated.")
            break
        i += 1
    else:
        dict[username] = password
        print(f"New user '{username}' added.")

    print(dict)
except Exception as e:
    print("Error:", e)


# largest among three numbers using while loop
try:
    a=10
    b=20
    c=30
    while True:
        if a>b:
            if a>c:
                print("a is the largest number")
                break
            else:
                print("c is the largest number")
                break
        else:
            if b>c:
                print("b is the largest number")
                break
            else:
                print("c is the largest number")
                break
except Exception as e:
    print("Error:", e)


# largest among three numbers using for loop
try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    c = int(input("Enter another number: "))

    for i in range(5):
        if a > b and a > c:
            print("a is the largest number")
        elif b > a and b > c:
            print("b is the largest number")
        else:
            print("c is the largest number")
except Exception as e:
    print("Error:", e)

# accounting system with login
try:
    users = {
        "user1": "pass123",
        "sanju": "1234",
        "ram": "ram123"
    }

    balance = {
        "user1": 5000,
        "sanju": 10000,
        "ram": 3000
    }
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users and users[username] == password:
        print("\nLogin successful!")
    else:
        print("Invalid username or password!")
        exit()

    while True:
        print("1. Check Balance")
        print("2. Add Balance")
        print("3. Withdraw Balance")
        print("4. Exit")

        choice = input("Enter your choice: ")

        # Check balance
        if choice == "1":
            print("Your balance is:", balance[username])

        # Add balance
        elif choice == "2":
            amount = int(input("Enter amount to deposit: "))
            balance[username] += amount
            print("Amount added successfully!")
            print("Updated balance:", balance[username])

        # Withdraw balance
        elif choice == "3":
            amount = int(input("Enter amount to withdraw: "))
            if amount > balance[username]:
                print("Insufficient balance!")
            else:
                balance[username] -= amount
                print("Withdrawal successful!")
                print("Updated balance:", balance[username])

        # Exit program
        elif choice == "4":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Try again.")

except Exception as e:
    print("Error:", e)



# search name in list using for loop
try:
    list=["sanju","ritika","sarah"]
    name=input("enter the name to be searched:")
    for i in list:
        if name==i:
            print("name found in the list")
            break
    else:
        print("name not found in the list")
except Exception as e:
    print("Error:", e)



# search name in dictionary using for loop
try:
    dict={"sanju":2121,"ritika":2020,"sarah":2222}
    dict1=dict.keys()
    name=(input("enter the name :"))
    for i in dict1:
        if name==i:
            print("name found in the dictionary")
            break
    else:
        print("name not found in the dictionary")
except Exception as e:
    print("Error:", e)



# update or add user in dictionary using for loop
try:
    dict = {
        "user1": "pass123",
        "user2": "hello456"
    }
    username = input("Enter username: ")
    password = input("Enter password: ")
    for i in dict:
        if username==i:
            dict[username] = password
            print(f"Password for '{username}' updated.")
            break
    else:
        dict[username] = password
        print(f"New user '{username}' added.")

    print(dict)
except Exception as e:
    print("Error:", e)



# simple calculator using match case
try:
    a=int(input("enter a number:"))
    b=int(input("enter another number:"))
    operation=input("enter operation (+,-,*,/):")
    match operation:
        case '+':
            result= a + b
            print("The result is:", result)
        case '-':
            result= a - b
            print("The result is:", result)
        case '*':
            result= a * b
            print("The result is:", result)
        case '/':
            if b != 0:
                result= a / b
                print("The result is:", result)
            else:
                print("Error: Division by zero is not allowed.")
        case _:
            print("Invalid operation. Please enter one of +, -, *, /.")
except Exception as e:
    print("Error:", e)



# largest among three numbers using if-elif-else
try:
    a = 10
    b = 20
    c = 30

    if a > b and a > c:
        print("a is the largest number")
    elif b > a and b > c:
        print("b is the largest number")
    else:
        print("c is the largest number")
except Exception as e:
    print("Error:", e)



# largest among three numbers using nested if-else
try:
    a=10
    b=20
    c=30
    if a>b:
        if a>c:
            print("a is the largest number")
        else:
            print("c is the largest number")
except Exception as e:
    print("Error:", e)



# simple calculator using if-elif-else
try:
     a=input("enter a number:")
     inta= int(a)
     b=input("enter another number:")
     intb= int(b)
     operation=input("enter operation (+,-,*,/):")
     if operation=='+':
         result= inta + intb
         print("The result is:", result)
     elif operation=='-':
         result= inta - intb
         print("The result is:", result)
     elif operation=='*':
         result= inta * intb
         print("The result is:", result)
     elif operation=='/':
         if intb != 0:
             result= inta / intb
             print("The result is:", result)
         else:
             print("Error: Division by zero is not allowed.")
     else:
         print("Invalid operation. Please enter one of +, -, *, /.")
except Exception as e:
    print("Error:", e)



# simple calculator performing all operations
try:
    a=input("enter a number:")
    inta= int(a)
    b=input("enter another number:")
    intb= int(b)
    result_add= print(inta + intb)
    result_sub= print(inta - intb)
    result_mul= print(inta * intb)
    if intb != 0:
        result_div= print(inta / intb)
    else:
        result_div= print("Error: Division by zero is not allowed.")
except Exception as e:
    print("Error:", e)



# --------------------------------------------------
# simple user registration and login system
# --------------------------------------------------

try:
    def register():
        username = input("Enter your username: ")
        file = open("credentials.txt","a")
        file.write(username+'-')
        file.close()
        
    def login():
        username = input("Enter your username: ")
        file = open("credentials.txt","r")
        content = file.read()
        file.close()
        list_content = content.split("-")
        if username in list_content:
            print("Login Successful")
        else:
            print("Login Failed")
        

    while True:
        choice = int(input("Enter 1 for register, 2 for login, 3 for exit: "))
        match choice:
            case 1 :
                register()
            case 2:
                login()
            case 3:
                break
            case _:
                print("Invalid Input. Please try again")

except Exception as e:
    print("Error:", e)





# --------------------------------------------------
# simple registration with password using file handling
# --------------------------------------------------

try:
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

        # Add new user
        new_user = {username:password, "balance": 0}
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
                    if user_dict[username] == password:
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
                if username in data:
                    current = data
                    break

            # ---- ACCOUNT ACTIONS ----
            if choice == "1":
                print("Your balance:", current[username]["balance"])

            elif choice == "2":
                amt = int(input("Enter amount to add: "))
                current[username]["balance"] += amt
                print("Amount added!")

            elif choice == "3":
                amt = int(input("Enter amount to withdraw: "))
                if amt > current[username]["balance"]:
                    print("Insufficient balance!")
                else:
                    current[username]["balance"] -= amt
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

except Exception as e:
    print("Error:", e)

