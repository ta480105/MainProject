import json

global candidate_id
idd = "a"
password = "a"
candidates = []
candidate_id = 0
voter_id = 0
voters = []



def dumpp():
    data = {
        "candidates": candidates,
        "voter": voters
    }
    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)
def loadd():
    try:
        global candidates,voters
        with open("data.json", "r") as file:
            data = json.load(file)
            candidates = data["candidates"]
            voters = data["voter"]
    except (FileNotFoundError, json.JSONDecodeError):
        candidates = []   
        voters = []         
loadd()



def add_candidate():
    candidant_name = input("Enter Your name: ")
    party_name = input("Enter party name: ")
    candidant_age = int(input("Enter your age: "))
    party_sysmbol = input("Enter party sysmbol: ")
    if len(candidates) == 0:
        candidate_id = 1
    else:
        candidate_id  = candidates[-1]["Candidant Id: "] + 1 
    if candidant_name == "":
        print("Name is empty")
        return
    elif party_name == "":
        print("party Name is empty")
        return
    elif candidant_age < 18:
        print("Age must above 18")
        return
    elif party_sysmbol == "":
        print("Party sysmol is empty")
        return
    else:
        print("Candidate Added Successfully!")
        print("----------------------")
    candidant = {
        "Candidant Id: ": candidate_id,
        "Name: " : candidant_name,
        "Party: " : party_name,
        "Age: " : candidant_age,
        "Sysmbol: " : party_sysmbol,
        "votes: ": 0
        }
    candidates.append(candidant)
    dumpp()



def remove_candidate():
    found = False
    user_delet = input("Enter candidant name for delet: ").lower()
    for i in candidates:
        if user_delet == i["Name: "].lower():
            candidates.remove(i)
            dumpp()
            print("sucesssfully delet")
            found = True
            break
    if not found:
            print("Not found")





def view_candidates():
    found = False
    print("=="*10)
    for i in candidates:
        found = True
        print("=="*10)
        print("Candidant Id: ", i["Candidant Id: "])
        print("Name: ", i["Name: "])
        print("Party: ",i["Party: "])
        print("Age: ",i["Age: "])
        print("Sysmbol: ",i["Sysmbol: "])
        print("=="*10)    
    
    if not found:
        print("No candidates available.")




def voter_register():
    print("========================\nVOTER REGISTRATION\n========================")
    voterr_name = input("Name: ")
    voter_age = int(input("Age: "))
    voter_gender = input("Gender: ")
    voter_aadhar = input("Aadhar number: ")
    voter_pas = input("Create password: ")
    if len(voters) == 0:
        voter_id = 1
    else:
        voter_id = voters[-1]["Voter id"] + 1
        loadd()
        
    if voterr_name == "":
        print("Name is empty")
        return
    
    elif voter_gender == "":
        print("Gender is empty")
        return
    
    elif voter_age < 18:
        print("Age must above 18")
        return
    elif len(voter_aadhar) !=12 or not voter_aadhar.isdigit():
        print("Invalid aadhar number")
        return

    elif voter_pas == "":
        print("Password is empty")
        return

        
    else:
        print("Registration Successful!")
        voter_information  = {
            "Voter id" : voter_id,
            "Voter Name": voterr_name,
            "Voter Gender" : voter_gender,
            "Voter age" : voter_age,
            "voter aadhar" : voter_aadhar,
            "Password" : voter_pas,
            "Has voter": False
        }

        print(f"Your Voter ID is: {voter_id}")
        print("----------------------")
        voters.append(voter_information)
        dumpp()



    


while True:
    print("========================")
    print("ADVANCED VOTING SYSTEM")
    print("========================")
    print("1. Admin Login")
    print("2. voter Login")
    print("3. Exit")
    user_choose = int(input("Choose: "))
    if user_choose == 1:
        user_ask_id = input("Enter Id: ")
        if user_ask_id == idd:
            user_ask_pass = input("Enter Password: ")
            if password == user_ask_pass:
                print("Login successful")
                while True:
                        print("========================")
                        print("Admin Login")
                        print("========================")
                        print("1. Add Candidate")
                        print("2. Remove Candidate")
                        print("3. View Candidates")
                        print("4. View All Voters")
                        print("5. View Results")
                        print("6. Reset Election")
                        print("7. Declare Winner")
                        print("8. Change Admin Password")
                        print("9. Logout")
                        main_menu_choose = int(input("Choose: "))
                        if main_menu_choose == 1:
                            add_candidate()
                        elif main_menu_choose == 2:
                            remove_candidate()
                        elif main_menu_choose == 3:
                            view_candidates()         
            else:
                print("Invalid password")
        else:
            print("Invalid ID")



    elif user_choose == 2:
        while True:
            print("========================")
            print("Voter Login")
            print("========================")
            print("1. Voter Register")
            print("2. Voter Login")
            print("3. View Candidates")
            print("4. Cast Vote")
            print("5. My Details")
            print("6. Logout")
            vote_ask = int(input("Choose: "))
            if vote_ask == 1:
                voter_register()


