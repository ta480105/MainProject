
expensive = []
try:
    while True:
        print("-" * 15)
        print("Expense Tracker")
        print("1. Add Expense")
        print("2. view Expense")
        print("3. Total Expense")
        print("4. Save to file")
        print("5. Exit")
        print("-" * 15)
        user = int(input("Choose a number: "))
        if user == 1:
            user_name = input("Enter your Expense name: ")
            user_amount = int(input("Enter amount: "))
            expense = {
                "Expense: " : user_name,
                "Amount: " : user_amount,
                
            }
            print("-" * 15)
            expensive.append(expense)
        
        elif user == 2:
            for expensivee in expensive:
                for key, value in expensivee.items():
                    print(key, value)

        elif user == 3:
            total = 0

            for expense in expensive:
                total = total + expense["Amount: "]

            print("Total Expense:", total)

        elif user == 4:
            user_find = input("Enter Expense name: ")
            found = False

            for find in expensive:
                if find["Expense: "] == user_find:
                    ans1 = print(find["Expense: "])
                    ans2 = print(find["Amount: "])
                    found = True
                    break

            if not found:
                print("Nahi mila")
        
        elif user == 5:
            file = open("myfile.txt", "w")

            for expense in expensive:
                file.write(expense["Expense: "])
                file.write("\n")

            file.close()
            print("Successful")

        elif user == 6:
            print("Thank you for visit again")
            break

        else:
            print("Wrong number choose")
except:
    print("Something is wrong try again pls")