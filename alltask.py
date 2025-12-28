#calculator using function
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
 
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero is not allowed."
operation = input("Enter operation (+, -, *, /): ")
if operation == '+':
    result = add(num1, num2)
    print("The result is:", result)
elif operation == '-':
    result = subtract(num1, num2)
    print("The result is:", result)
elif operation == '*':
    result = multiply(num1, num2)
    print("The result is:", result)
elif operation == '/':
    result = divide(num1, num2)
    print("The result is:", result)


#multiplication table
num=int(input("enter a number:"))
for i in range(1, 11):
    print("=", num*i)



#print even or odd
num=int(input("enter a number:"))
if num%2==0:
    print("the number is even")
else:
    print("the number is odd")  



#check palindrome
n = (input("Enter a number: "))
if n == n[::-1]:
     print("Palindrome")
else:
    print("Not Palindrome")


#login without registration with function
def login():
    username = input("Username: ")
    password = input("Password: ")

    if username == "admin" and password == "1234":
        print("Login Successful")
    else:
        print("Login Failed")

login()



#print even numbers from list
numbers = [1, 2, 3, 4, 5, 6, 8, 10]

for n in numbers:
    if n % 2 == 0:
        print(n)



#using list comprehension
numbers = [1, 2, 3, 4, 5, 6, 8, 10]
print([n for n in numbers if n % 2 == 0])


#login and registration system with list of dictionaries
usernames = []

def register():
    username = input("Create username: ")

    # check if username already exists
    for user in usernames:
        if username in user:
            print("Username already exists! Try another.\n")
            return   # stop registration

    password = input("Create password: ")
    dict_store = {username: password}
    usernames.append(dict_store)
    print("Registration Successful!\n")
    print(usernames)

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    for user in usernames:
        if username in user and user[username] == password:
            print("Login Successful!")
            break
    else:
        print("Login Failed")

while True:
    choice = int(input("enter 1 to register or 2 to login and 3 to exit: "))
    
    match choice:
        case 1:
            register()
        case 2:
            login()
        case 3:
            print("Exiting the program.")
            break
        case _:
            print("Invalid choice. Please try again.")



#search name in list using while loop
    list=["sanju","ritika","sarah"]
    name=input("enter the name to be searched:")
    while True:
        if name in list:
            print("name found in the list")
            break
        else:
            print("name not found in the list")
            break 

#search name in dictionary using while loop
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

#update or add user in dictionary using while loop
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
        break   # loop ends → else will NOT run
    i += 1
else:
    # Runs only if loop finishes WITHOUT break
    dict[username] = password
    print(f"New user '{username}' added.")

print(dict)


#largest among three numbers using while loop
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

#largest among three numbers using for loop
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





#accounting system with login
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

#search name in list using for loop
list=["sanju","ritika","sarah"]
name=input("enter the name to be searched:")
for i in list:
    if name==i:
        print("name found in the list")
        break
else:
    print("name not found in the list")





#search name in dictionary using for loop
dict={"sanju":2121,"ritika":2020,"sarah":2222}
dict1=dict.keys()
name=(input("enter the name :"))
for i in dict1:
    if name==i:
        print("name found in the dictionary")
        break
else:
    print("name not found in the dictionary")       


#update or add user in dictionary using for loop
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


#simple calculator using match case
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
        


#largest among three numbers using if-elif-else
a = 10
b = 20
c = 30

if a > b and a > c:
    print("a is the largest number")
elif b > a and b > c:
    print("b is the largest number")
else:
    print("c is the largest number")




#largest among three numbers using nested if-else
a=10
b=20
c=30
if a>b:
    if a>c:
        print("a is the largest number")
    else:
     print("c is the largest number")



#simple calculator using if-elif-else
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
    




#simple calculator performing all operations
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
