# a = int(input("Enter a number: "))
# b = int(input("Enter another number: "))
# c = int(input("Enter another number: "))

# for i in range(5):
#     if a > b and a > c:
#         print("a is the largest number")
#     elif b > a and b > c:
#         print("b is the largest number")
#     else:
#         print("c is the largest number")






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


