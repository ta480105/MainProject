 
balance = 1000
id = "tabish"
password = "tabishalam" 
new_pass = ""
History = []
num = 0

print("MINI ATM SYSTEM")
user_id = input("Enter your ID: ")
if id == user_id:
    print("Please Enter your password")
    user_pass = input("Enter your password: ")
    
    if user_pass == password:
        print("Login succesfull")
        while True:
            try:
                print("--" * 5)
                print("MINI ATM SYSTEM")
                print("1. Check balance")
                print("2. Deposit Money")
                print("3. Withdraw Money")
                print("4. Transaction History")
                print("5. Exit")
                print("6. Change Password")
                print("7. Fast Cash")
                        
                user_ans = int(input("Choose a number: "))
                        
                if user_ans == 1:
                    print(f"Your balance is {balance}")
                    History.append(f"1 Check balance: {balance}")


                elif user_ans == 2:

                    user_deposit = int(input("Enter Deposite Money: "))
                    if user_deposit > 0:
                        balance += user_deposit
                    else:
                        print("Enter a valid amount")
                    print(f"Your balance is {balance}")
                    History.append(f"Deposited ₹{user_deposit}")

                elif user_ans == 3:
                    user_withdraw = int(input("Enter Withdraw Money: "))
                    if user_withdraw <= 0:
                        print("Enter a valid amount")

                    if user_withdraw <= balance:
                        balance = balance - user_withdraw
                        print(f"Your balance is {balance}")
                        History.append(f"Withdrawn ₹{user_withdraw}")
                    else:
                        print("Check your withdraw balance")

                elif user_ans == 4:
                    if len(History) == 0:
                        print("No transactions Found")
                    else:
                        for i in History:
                            print(i)

                elif user_ans == 5:
                    print("Thank you visit again")
                    break

                elif user_ans == 6:
                    user_id_check = input("Enter your ID: ")
                    if id == user_id_check:
                        user_pass = input("Enter your password: ")
                        
                        if user_pass == password:
                            print("Process for changing password:")
                            new_pass = input("Enter New password: ")
                            confirm_pass = input("Confirm New password: ")
                        

                            if new_pass == confirm_pass :
                               password = new_pass 
                               print("Password successfully updated!")
                               History.append(f"Password change  ")
                            else:
                                print("Passwords do not match")

                        else:
                            print("Your current password is wrong")  
                    else:
                        print("Your id is wrong") 

                elif user_ans == 7:
                        print("--" * 5)
                        print("Welcome to Fast CASH")
                        print("1. ₹100")
                        print("2. ₹500")
                        print("3. ₹1000")
                        print("4. ₹2000")
                        fast_user = int(input("Choose a number: "))

                        if fast_user == 1:
                            if balance >= 100:
                                balance = balance - 100
                                History.append(f"Fast Cash withdraw ₹100")
                                print(balance)
                            else:
                                print("Check your balance")

                        elif fast_user ==2:
                                if balance >= 500:
                                    balance = balance - 500
                                    History.append(f"Fast Cash withdraw ₹500")
                                    print(balance)
                                else:
                                    print("Check your balance")
                        elif fast_user == 3:
                            if balance >= 1000:
                                balance = balance - 1000
                                History.append(f"Fast Cash withdraw ₹1000")
                                print(balance)
                            else:
                                print("Check your balance")
                        elif fast_user == 4:
                            if balance >= 2000:
                                balance = balance - 2000
                                History.append(f"Fast Cash withdraw ₹2000")
                                print(balance)
                            else:
                                print("check your balance")
                        else:
                            print("Enter valid number")
                            

                else:
                    print("Choice invalid")
            except ValueError:
                print("Please enter only number")
    else:
        print("Your password is worng")
else:
    print("Your id is wrong")
