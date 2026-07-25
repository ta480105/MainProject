import json
found = False

secure = []

def dumpp():
    
    file = open("data.json", "w")
    json.dump(secure, file, indent = 4)
    
    file.close()

def loadd():
    try:
        global secure
        file = open("data.json", "r")
        secure = json.load(file)
        file.close()
    except(FileNotFoundError, json.JSONDecodeError):
        secure = []

loadd()

def login():
    user_login = input("Enter username: ")
    user_login_1  = input("Enter password: ")
    found = False
    for i in secure:
        if user_login == i["username"] and user_login_1 == i["password"]:
            found = True
            print("Login successfuly")
            break
        
    if not found:
        print("Invalid username or password")

def delet ():
    found = False
    delet = input("Enter username: ")
    for i in secure:
        if delet == i["username"]:
            secure.remove(i)
            dumpp()
            print("Delet successfully")
            found = True
            break
    if not found:
         print("Invalid")

def show():
    for i in secure:
        print(f"Username: {i['username']}")
    if not found:
        print("Invlaid")




while True:
    print("========== LOGIN SYSTEM ==========")
    print("1. Register")
    print("2. Login")
    print("3. Show users")
    print("4. Delet user")
    print("5. Exit")
    found = False
    user_ask = int(input("Choose: "))
    if user_ask == 1:
        user_name = input("Enter a username: ")
        user_pass = input("Enter Password: ")
        for i in secure:
            if user_name == i["username"]:
                found = True
                print("Username already taken")
                break
        if not found:
            data = {
     "username": user_name,
     "password": user_pass
}
            secure.append(data)
            dumpp()
            print("Register successful")
    elif user_ask == 2:
        login()
    elif user_ask == 3:
        show()
    elif user_ask == 4:
        delet()
    elif user_ask == 5:
        print("Thank you")
        break


        
    


 



