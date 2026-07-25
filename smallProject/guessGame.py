import random

secret = random.randint(0, 100)
attempts = 0


while True:
    try:
        user_Guess = int(input("Guess the number between 0-100: "))
        

        if user_Guess < 0 or user_Guess > 100:
            print("Please enter a number between 0 and 100")
            continue

        attempts+= 1

        if secret < user_Guess :
            print("Too High")
        elif secret > user_Guess:
            print("Too Low")
        elif secret == user_Guess:
            print("WOW You Win")
            print(f"Apne {attempts} attempts guess kiya hai")
            break

        if attempts == 7:
            print(f"Game over{secret}")
            print(f"Tum 7 mein se 7 attempts use kar chuke ho!")
            break   
        
    except ValueError:
            print("Sirif number dalo")
        


 



