import random

user_score = 0
computer_score = 0

choices = ["rock", "paper", "scissors"]

while user_score < 3 and computer_score < 3:

    computer = random.choice(choices)
    user = input("Choose (rock/paper/scissors): ").lower()

    if user not in choices:
        print("Invalid input")
        continue

    if computer == user:
        print("Tie")

    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        
        print("Tum jeet gaye")
        user_score += 1

    else:
        print("Computer jeet gaya")
        computer_score += 1

    print(f"Score: Tum {user_score} - Computer {computer_score}")

# 🏆 Final winner
if user_score > computer_score:
    print("Final Winner: Tum 🎉")
else:
    print("Final Winner: Computer 💻")