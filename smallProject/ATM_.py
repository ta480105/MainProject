balance = 1000
pin = 1321
attempts = 0

while True:
    try:
        user_Pin = int(input("Enter your ATM pin: "))
        attempts+= 1
        if user_Pin == pin:
            print("Login successful\n")
            break
        if attempts == 3:
            print("aapka ka attempt khatam ho gaya hai")
            break
            

        else:
            print("Retry")
            
            
    except ValueError:
        print("Sirf numbers dalo")

while True:
    
    try:
        print("1 → Check balance")
        print("2 → Deposit")
        print("3 → Withdraw")
        print("4 → Exit")


            
        choice = int(input("Choice the number(1/2/3/4): "))

        
        if choice ==1:
            print(f"\nApka balance hai {balance} Rupees \n")
                
        elif choice ==2:
            deposit = int(input("Deposit Amount: "))
            balance += deposit
            print(f"\nApka ka balance hai{balance}\nThank you")
                
        elif choice == 3:
            withdraw = int(input("Withdraw Amount: "))
            if withdraw > balance:
                print("Insufficient balance")
            else:
                balance -= withdraw
                print(f"\nApka ka balance hai {balance}\nThank you")
                
        elif choice == 4:
            print("Thank you\nVisit again")
            break
        else:
            print("Invalid choice")

        if attempts == 3:
            print("aapka ka attempt khatam ho gaya hai")
            break
                          
    except ValueError:
        print(f"\nSirif numbers dalo\n")        
        


    