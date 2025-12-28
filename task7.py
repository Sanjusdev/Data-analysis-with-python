list=["sanju","ritika","sarah"]
    name=input("enter the name to be searched:")
    while True:
        if name in list:
            print("name found in the list")
            break
        else:
            print("name not found in the list")
            break 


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