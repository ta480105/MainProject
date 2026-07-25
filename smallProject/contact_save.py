import json
contacts = []

def show():
     for i in contacts:
              print("==" * 10)
              print(f"Name: {i['name']}")
              print(f"phone: {i['phone']}")
              print("==" * 10)

def loadd():
    global contacts
    file = open("contacts.json", "r")
    contacts = json.load(file)
    file.close()
def dumpp():
        file = open("contacts.json", "w")
        json.dump(contacts,file)
        file.close()
     


while True:
        try:
            try:
                file = open("contacts.json", "r")
                file1 = json.load(file)
                contacts = file1
                file.close()
            except (FileNotFoundError, json.JSONDecodeError):
                contacts = []
            
            user_data = {
                "name" : "",
                "phone" : ""
            }


            print("Contacts Book")
            print("1. Add Contact")
            print("2. Show Contacts")
            print("3. Search Contact")
            print("4. Delet contact")
            print("5. Exit")
            user_ask = int(input("Choose: "))
            if user_ask == 1:
                    user_name = input("Enter Name: ").capitalize()
                    user_phone = (input("Enter Phone: "))
                    if len(user_phone) ==  10:
                        user_data["name"] = user_name
                        user_data["phone"] = int(user_phone)
                        contacts.append(user_data)
                        dumpp()
                        print("Successfully added")
                    else:
                        print("Enter full number")

            elif user_ask == 2:
                show()
            elif user_ask == 3:
                user_search = input("Enter name: ").capitalize()
                found = False
                for i in contacts:           
                    if user_search == i["name"]:
                        
                        print("==" * 10)
                        print(f"Name: {i['name']}")
                        print(f"phone: {i['phone']}")
                        print("==" * 10)
                        found = True
                        break   
                if not found:
                        print("Not found")

            elif user_ask == 4:
                found = False
                user_delet = input("Enter Name: ").capitalize()
                for i in contacts:
                        if user_delet == i["name"]:
                            contacts.remove(i)
                        dumpp()
                        print("Sucessfully delet")
                        found = True
                        break
                if not found:
                            print("Not found")

            elif user_ask == 5:
                print("Thank you")
                break
        except ValueError:
              print("Enter correct details")


            


                    
            
