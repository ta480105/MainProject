import json

data = {
    "balance": 0,
    "transactions": []
}

income = {
        "type": "",
        "amount": 0
     } 


def dumpp():
    file = open("Transaction.json", "w")
    json.dump(data,file,indent=4)
    file.close()
def loadd():
     try:
        global data
        file = open("Transaction.json", "r")
        data = json.load(file)
        file.close()
     except (FileNotFoundError, json.JSONDecodeError):
          data = {
    "balance": 0,
    "transactions": []
}

loadd()       

while True:
    try:
        print("========== PERSONAL FINANCE MANAGER ==========")
        print("1. Add income")
        print("2. Add expense")
        print("3. Show balance")
        print("4. Show transaction")
        print("5. Exit")
        user_choose = int(input("Choose: "))  
        if user_choose == 1:
            user_income = (input("Enter type: "))
            user_amount = (int(input("Enter amount: ")))
            income["type"] = user_income
            income["amount"] = user_amount
            data["balance"] += user_amount
            data["transactions"].append(income)
            dumpp()
            print("Income added successfully")


        elif user_choose == 2:
            user_expense = input("Enter type: ")
            user_amount = int(input("Enter amount: "))
            income["amount"] = user_amount
            income["type"] = user_expense
            if data["balance"] >= user_amount:
                data["balance"] -= user_amount
                data["transactions"].append(income)
                dumpp()
                print("Expense amount successfully")
            else:
                print("Insufficient Balance")

        elif user_choose == 3:
                
                print(f"Balance: {data['balance']}")

        elif user_choose == 4:
            for i in data["transactions"]:
                print("====================")
                print(f"Type: {i['type']}")
                print(f"Amount: {i['amount']}")
                print("====================")

        elif user_choose == 5:
            dumpp()
            print("Thank you")
            break
    except ValueError:
        print("Enter correct details")
    
    
