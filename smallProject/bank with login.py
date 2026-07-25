accounts = []


while True:
    try:
        print("====== BANK MANAGEMENT SYSTEM ======")
        print("1. Create Account\n2. Login\n3. Exit")
        choose = int(input("Choose: "))
        if choose == 1:

            acc1  = {       
        "username" : "",
        "password" : "",
        "balance" : 1000
        }
            

            print("Account Selected")
            user_id = input("Enter your id: ")


            acc1["username"] = user_id
            user_pass = input("Enter your password: ")


            acc1["password"] = user_pass
            accounts.append(acc1)


            print("Account create successfully")
            print(accounts)

        elif choose == 2:
            print("Login Selected")
            found = False
            user_username = input("Enter Your id: ")
            found = False
            for acc in accounts:

                if acc["username"] == user_username:
                    found = True
                    user_password = input("Enter Your Password: ")

                    if acc["password"] == user_password:
                        print("Login successfully")
                        
                        while True:
                            print("====== BANK SYSTEM ======")

                            print("1. Check Balance\n2. Deposit\n3. Withdraw\n4. Change password\n5.Logout")
                            user_choose =  int(input("Choose: "))

                            if user_choose == 1:
                                print(f"Your balance is {acc['balance']}")

                            elif user_choose == 2:

                                user_deposit = int(input("Enter deposit amount: "))
                                if user_deposit > 0:
                                    acc["balance"] = user_deposit + acc["balance"]

                                print(acc["balance"])

                            elif user_choose == 3:
                                user_withdraw  = int(input("Enter your withdraw amaount: "))
                                if acc["balance"] >= user_withdraw:
                                    acc["balance"] = acc["balance"] - user_withdraw
                                    print(acc["balance"])
                                    print("Transaction successfully")
                                else:
                                    print("Check your amount")
                                    print("Transaction failed")     

                            elif user_choose == 4:
                                change_com = input("Enter your password: ")
                                if acc["password"] == change_com:
                                    change_pass = input("Enter your New Password: ")
                                    com_pass = input("Enter comfirm Password")
                                    if change_pass == com_pass:
                                        acc["password"] = change_pass
                                        print("Password Change successfully")
                                    else:
                                        print("Invalid password")
                                else:
                                    print("Current password is incorrect")

                            elif user_choose == 5:
                                print("Thank you for using Apna Bank")
                                break
                    else:
                        print("Password is wrong")

            if found == False:
                print("Create an Account")      

    except ValueError:
        print("Error pls try agian")      




        